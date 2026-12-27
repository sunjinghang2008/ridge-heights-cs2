"""Stage, compile and optionally start a local CS2 Workshop Tools add-on."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from map_source import ARCHIVE, CHECKSUM, MAP, MAP_FILE, PROJECT, ROOT, digest, unpack, verify

SCRATCH = ROOT / ".build"
SOURCE_SUFFIXES = {".vmat", ".exr", ".tga", ".png", ".svg", ".vtex", ".js", ".css", ".xml"}
TYPES = {".js": ".vjs_c", ".vmat": ".vmat_c", ".vtex": ".vtex_c", ".xml": ".vxml_c",
         ".css": ".vcss_c", ".svg": ".vsvg_c", ".vmap": ".vpk"}
LIGHTING = ["-world", "-phys", "-vis", "-bakelighting", "-lightmapLocalCompile",
            "-lightmapMaxResolution", "4096", "-lightmapVRadQuality", "1"]


def source_files():
    root = ROOT / "content" / PROJECT
    for f in sorted(root.rglob("*")):
        if f.is_symlink() or not f.resolve().is_relative_to(root.resolve()):
            raise ValueError(f"External file in the source tree: {f}")
        if f.is_file() and f.suffix in SOURCE_SUFFIXES:
            yield "content", f.relative_to(root), f
    for name in ("addoninfo.txt", "resource/overviews/" + MAP + ".txt"):
        src = ROOT / "game" / PROJECT / name
        if not src.is_file() or not src.resolve().is_relative_to((ROOT / "game" / PROJECT).resolve()):
            raise ValueError(f"Missing add-on descriptor: {name}")
        yield "game", Path(name), src


def stage(root, name, update):
    # The only destinations are two sibling addon directories.
    if not re.fullmatch(r"[a-z][a-z0-9_]{2,47}", name):
        raise ValueError("Choose a simple lowercase add-on name.")
    dirs = {side: root / side / "csgo_addons" / name for side in ("content", "game")}
    for folder in dirs.values():
        if not folder.parent.is_dir() or folder.resolve().parent != folder.parent.resolve():
            raise ValueError(f"Expected a local CS2 add-on parent: {folder.parent}")
        if folder.is_symlink() or folder.resolve().name != name:
            raise ValueError("Do not stage through links.")
    state = SCRATCH / (name + ".json")
    existing = any(p.exists() for p in dirs.values())
    previous = {}
    if existing:
        if not update or not state.is_file():
            raise FileExistsError("Add-on already exists. Use a fresh --addon, or --update for a prior staging from this checkout.")
        old = json.loads(state.read_text(encoding="utf-8"))
        if old["root"] != str(root) or old["addon"] != name:
            raise ValueError("Unrelated destination. Choose a fresh add-on name.")
        previous = old["files"]
    sha, _ = verify()
    plan = []
    hashes = {}
    # Preflight every source before the first write. Never overwrite edits saved in Hammer.
    for side, rel, src in [*source_files(), ("content", Path("maps") / MAP_FILE.name, ARCHIVE)]:
        path = dirs[side] / rel
        if path.is_symlink() or not path.resolve().is_relative_to(dirs[side].resolve()):
            raise ValueError(f"Refusing to write outside the add-on: {path}")
        key = side + "/" + rel.as_posix()
        wanted = sha if src == ARCHIVE else digest(src)
        hashes[key] = wanted
        if path.is_file():
            actual = digest(path)
            if actual == wanted:
                continue
            if previous.get(key) != actual:
                raise ValueError(f"Keeping a local edit: {path}. Import it or use a different add-on name.")
        plan.append((src, path, wanted))
    if set(previous) - set(hashes):
        raise ValueError("The source tree removed files. Choose a new add-on name to avoid stale assets.")
    if not existing:
        for directory in dirs.values():
            directory.mkdir()
    for src, path, wanted in plan:
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=path.parent) as temp:
            candidate = Path(temp) / path.name
            if src == ARCHIVE:
                unpack(candidate)
            else:
                shutil.copyfile(src, candidate)
            if digest(candidate) != wanted:
                raise ValueError(f"Source changed during build: {src}")
            key = path.relative_to(dirs["content"] if path.is_relative_to(dirs["content"]) else dirs["game"])
            kind = "content" if path.is_relative_to(dirs["content"]) else "game"
            if path.exists() and digest(path) != previous.get(kind + "/" + key.as_posix()):
                raise ValueError(f"Source changed during build: {path}")
            candidate.replace(path)
    SCRATCH.mkdir(exist_ok=True)
    record = {"root": str(root), "addon": name, "files": hashes}
    state.write_text(json.dumps(record, indent=2), encoding="utf-8")
    print(f"Staged {len(plan)} changed files. Verified {len(hashes)} input files.", flush=True)
    return dirs["content"], dirs["game"]


def compile_addon(root, name, tools, src, dst, assets_only):
    compiler = tools / "game/bin/win64/resourcecompiler.exe"
    if not compiler.is_file() or not (root / "game/csgo/gameinfo.gi").is_file():
        raise FileNotFoundError("Install CS2 Workshop Tools and check --cs2-root.")
    logdir = SCRATCH / name
    logdir.mkdir(exist_ok=True, parents=True)
    base = [str(compiler), "-game", str(root / "game/csgo"), "-addon", name,
            "-nop4", "-noassert", "-unbufferedio", "-fshallow"]
    inputs = [rel for side, rel, src_file in source_files() if side == "content" and rel.suffix in TYPES]
    order = [".js", ".css", ".xml", ".svg", ".vtex", ".vmat"]
    inputs.sort(key=lambda r: (order.index(r.suffix), r.as_posix()))
    if not assets_only:
        inputs.append(Path("maps") / MAP_FILE.name)
    for i, rel in enumerate(inputs, 1):
        target = dst / rel.with_suffix(TYPES[rel.suffix])
        flags = LIGHTING if rel.suffix == ".vmap" else []
        logfile = logdir / (rel.as_posix().replace("/", "_") + ".log")
        print(f"[{i}/{len(inputs)}] {rel.as_posix()}", flush=True)
        cmd = [*base, *flags, "-i", str(src / rel)]
        with logfile.open("wb") as stream:
            proc = subprocess.run(cmd, cwd=root, stdout=stream, stderr=subprocess.STDOUT)
        report = logfile.read_text(encoding="utf-8", errors="replace")
        if (proc.returncode != 0 or not re.search(r"OK: \d+ compiled, 0 failed", report)
                or not target.is_file() or target.stat().st_size < 64):
            raise RuntimeError(f"Compile failed for {rel}. Check {logfile}")
    print("Build complete. Logs in", logdir)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cs2-root", required=True, type=Path, help="CS2 folder containing both content and game")
    parser.add_argument("--tools-root", type=Path, help="Optional separate CS2 Workshop Tools installation")
    parser.add_argument("--addon", default="ridge_heights_dev")
    parser.add_argument("--update", action="store_true", help="Refresh this checkout's previously staged, unmodified inputs")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--stage-only", action="store_true", help="Only copy and decompress sources")
    mode.add_argument("--assets-only", action="store_true", help="Recompile scripts and art, leaving the map untouched")
    parser.add_argument("--play", action="store_true", help="Open this local map after a full build")
    opts = parser.parse_args()
    if opts.play and (opts.assets_only or opts.stage_only):
        parser.error("--play is available after a full build only")
    root = opts.cs2_root.resolve()
    tools = opts.tools_root.resolve() if opts.tools_root else root
    if not opts.stage_only and not (tools / "game/bin/win64/resourcecompiler.exe").is_file():
        parser.error("No Workshop Tools compiler in the chosen installation")
    src, dst = stage(root, opts.addon, opts.update)
    if opts.stage_only:
        print("Hammer source:", src / "maps" / MAP_FILE.name)
        return
    compile_addon(root, opts.addon, tools, src, dst, opts.assets_only)
    if opts.assets_only:
        return
    print("Map built:", dst / "maps" / (MAP + ".vpk"))
    print("Local command: map_workshop", opts.addon, MAP)
    if opts.play:
        game = root / "game/bin/win64/cs2.exe"
        subprocess.Popen([str(game), "-steam", "-tools", "-addon", opts.addon, "-novid",
                          "+map_workshop", opts.addon, MAP], cwd=game.parent)


if __name__ == "__main__":
    main()

"""Round-trip the Hammer source map. Only Python's standard library is needed."""
import argparse
import gzip
import hashlib
import os
from pathlib import Path
import re
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PROJECT = Path("csgo_addons/ridge_heights_n")
MAP = "ridge_heights_f"
MAP_FILE = ROOT / "content" / PROJECT / "maps" / (MAP + ".vmap")
ARCHIVE = MAP_FILE.with_suffix(".vmap.gz")
CHECKSUM = MAP_FILE.with_suffix(".vmap.sha256")
CHUNK = 1024 * 1024
FORMAT = re.compile(rb"^<!-- dmx encoding (?:keyvalues2|binary) [0-9]+ format vmap [0-9]+ -->")
MAX_SIZE = 1024 * CHUNK


def digest(path):
    value = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(CHUNK), b""):
            value.update(block)
    return value.hexdigest()


def expected_hash():
    value, filename = CHECKSUM.read_text("ascii").strip().split()
    if filename != MAP_FILE.name or not re.fullmatch("[0-9a-f]{64}", value):
        raise ValueError("Invalid map checksum record.")
    return value


def copy_map(src, dst=None):
    total = 0
    value = hashlib.sha256()
    for chunk in iter(lambda: src.read(CHUNK), b""):
        if not total and not FORMAT.match(chunk):
            raise ValueError("The input does not have a Hammer VMAP header.")
        total += len(chunk)
        if total > MAX_SIZE:
            raise ValueError("Map exceeds the 1 GiB expansion limit.")
        value.update(chunk)
        if dst is not None:
            dst.write(chunk)
    if not total:
        raise ValueError("Empty map.")
    return value.hexdigest(), total


def verify(src=ARCHIVE, dst=None, checksum=None):
    expected = expected_hash() if checksum is None else checksum
    with gzip.open(src, "rb") as stream:
        actual, size = copy_map(stream, dst)
    if actual != expected:
        raise ValueError("VMAP SHA-256 does not match. No map was installed.")
    return actual, size


def unpack(target):
    if target.exists():
        if not target.is_symlink() and target.is_file() and digest(target) == expected_hash():
            verify()
            print("Already present and verified:", target)
            return
        raise FileExistsError(f"Keeping your existing file: {target}. Choose a new --output.")
    if target.is_symlink():
        raise FileExistsError(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as temp:
        plain = Path(temp) / MAP_FILE.name
        with plain.open("xb") as out:
            value, size = verify(dst=out)
        # Windows rename and POSIX link both fail if the destination already exists.
        if os.name == "nt":
            plain.rename(target)
        else:
            os.link(plain, target)
    print("Verified and unpacked:", size, value, target)


def pack(source):
    if source.suffix.lower() != ".vmap" or not source.is_file() or source.is_symlink():
        raise ValueError("Select the edited .vmap file, not the compressed copy.")
    with tempfile.TemporaryDirectory(dir=ARCHIVE.parent) as temp:
        work = Path(temp)
        gz = work / ARCHIVE.name
        sums = work / CHECKSUM.name
        with source.open("rb") as stream, gz.open("xb") as raw:
            with gzip.GzipFile(filename="", mode="wb", fileobj=raw, compresslevel=6, mtime=0) as out:
                value, size = copy_map(stream, out)
        verify(gz, checksum=value)
        if value != digest(source):
            raise ValueError("The source changed while packing. Save in Hammer and retry.")
        if ARCHIVE.exists() and CHECKSUM.exists() and value == expected_hash():
            verify()
            print("No map changes.")
            return
        sums.write_bytes(f"{value}  {MAP_FILE.name}\n".encode("ascii"))
        os.replace(gz, ARCHIVE)
        os.replace(sums, CHECKSUM)
    print("Packed and verified:", size, value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("verify", help="Check the stored source without unpacking it")
    extract = commands.add_parser("unpack", help="Write an editable map without replacing other work")
    extract.add_argument("--output", type=Path, default=MAP_FILE)
    save = commands.add_parser("pack", help="Update the tracked gzip and SHA-256 from a saved Hammer file")
    save.add_argument("--input", type=Path, default=MAP_FILE)
    args = parser.parse_args()
    if args.command == "verify":
        value, size = verify()
        print("Verified VMAP:", size, value)
    elif args.command == "unpack":
        unpack(args.output)
    else:
        pack(args.input)


if __name__ == "__main__":
    main()

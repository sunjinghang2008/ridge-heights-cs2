"""Load local fonts and the exact crest from the included Blender scene.
Called by assemble.py in the shared generator namespace. No network calls.
"""
import hashlib

OUT = ROOT / "build"
OUT.mkdir(exist_ok=True)
font_dir = Path(os.environ.get("HONGLING_FONTS", Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"))
available = {p.name.casefold(): p for p in font_dir.iterdir() if p.is_file()} if font_dir.is_dir() else {}
def fontpath(filename):
    path = available.get(filename.casefold(), available.get("simkai.ttf"))
    if path is None:
        raise FileNotFoundError("Please point HONGLING_FONTS to a folder with simkai.ttf. See model/README.md.")
    if filename.casefold() not in available:
        print("Font fallback:", filename, "->", path.name, flush=True)
    return path

fontpath("simkai.ttf")
def ensure_emblem():
    dest = OUT / "emblem1.jpg"
    expected = "1c035eef75f944b72c0725b9eca85a8393cce14cd2bc6b51b2aed89c8bae9ec3"
    if dest.exists():
        if hashlib.sha256(dest.read_bytes()).hexdigest() != expected:
            raise ValueError("Unexpected image in build/emblem1.jpg. Back it up outside build/ before continuing.")
        return
    src = ROOT / "scene" / "红岭中学-v0.15.blend"
    with bpy.data.libraries.load(str(src), link=False) as (available_assets, selected):
        selected.images = [n for n in available_assets.images if n.endswith("1981.jpg")]
    if len(selected.images) != 1:
        raise ValueError("Expected a single packed crest in the included .blend")
    image = selected.images[0]
    try:
        raw = bytes(image.packed_file.data)
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError("Packed crest differs from the reviewed 640 px image")
        with dest.open("xb") as f:
            f.write(raw)
    finally:
        bpy.data.images.remove(image, do_unlink=True)
ensure_emblem()

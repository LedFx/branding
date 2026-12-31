"""Makes every file of this repository from the drawings: uv run build.py

With --check it changes nothing, and fails when a committed file differs.
"""

import io
import struct
import sys
from pathlib import Path

import oxipng
import resvg_py
from PIL import Image

from draw import FRAMES, SECONDS, SETUP_HEADER, SETUP_SIDE, SMALL, Drawing, animation, drawings

ROOT = Path(__file__).parent
PICTURES = drawings()

ICON_SIZES = (16, 20, 24, 32, 40, 48, 64, 96, 128, 180, 192, 256, 512, 1024, 2048)
ICO_SIZES = (16, 20, 24, 32, 40, 48, 64, 128, 256)

PREVIEWS = (
    "icon",
    "icon-bold",
    "square",
    "maskable",
    "ring",
    "fx-white",
    "fx-black",
    "wide-on-light",
    "wide-on-dark",
    "banner",
    "social",
    "discord-banner",
    "setup-side",
    "setup-header",
    "uninstall",
)

# The scalings of Windows, in percent, that the setup has pictures for.
SCALINGS = (100, 125, 150, 175, 200, 225, 250, 300)

# File, drawing, width, height.
PNGS = (
    *(
        (
            f"windows/setup-{name}-{percent}.png",
            f"setup-{name}",
            *(-(-n * percent // 100) for n in size),
        )
        for name, size in (("side", SETUP_SIDE), ("header", SETUP_HEADER))
        for percent in SCALINGS
    ),
    *((f"icon/icon-{size}.png", "icon", size, size) for size in ICON_SIZES),
    ("icon/tray-512.png", "icon-bold", 512, 512),
    ("square/square-512.png", "square", 512, 512),
    ("square/square-1024.png", "square", 1024, 1024),
    ("web/apple-touch-icon.png", "square", 180, 180),
    ("web/icon-192.png", "icon", 192, 192),
    ("web/icon-512.png", "icon", 512, 512),
    ("web/icon-maskable-512.png", "maskable", 512, 512),
    ("mac/menubarTemplate.png", "fx-black", 18, 18),
    ("mac/menubarTemplate@2x.png", "fx-black", 36, 36),
    ("mac/menubarTemplate@3x.png", "fx-black", 54, 54),
    ("windows/uninstall-512.png", "uninstall", 512, 512),
    ("mark/ring-512.png", "ring", 512, 512),
    *(
        (f"mark/fx-{color}-{width}x{height}.png", f"fx-{color}", width, height)
        for color in ("white", "black")
        for width, height in ((200, 125), (512, 512), (1024, 640))
    ),
    ("wide/wide-on-light.png", "wide-on-light", 1517, 608),
    ("wide/wide-on-dark.png", "wide-on-dark", 1517, 608),
    ("wide/banner.png", "banner", 1320, 512),
    ("wide/social-preview.png", "social", 1280, 640),
    ("wide/discord-banner.png", "discord-banner", 1360, 480),
)


def render(drawing: Drawing, width: int, height: int) -> Image.Image:
    data = resvg_py.svg_to_bytes(svg_string=drawing.svg(width, height), skip_system_fonts=True)
    return Image.open(io.BytesIO(data)).convert("RGBA")


def picture(name: str, width: int, height: int) -> Image.Image:
    """A drawing as pixels; the small sizes have drawings of their own."""
    if width in SMALL and f"small/{name}-{width}" in PICTURES:
        name = f"small/{name}-{width}"
    return render(PICTURES[name], width, height)


def png(image: Image.Image) -> bytes:
    raw = oxipng.RawImage(image.tobytes(), *image.size)
    return raw.create_optimized_png(level=4)


def ico(name: str, sizes: tuple[int, ...]) -> bytes:
    """A Windows icon: bitmaps, which every program can read, and 256 as a PNG."""
    entries, body = b"", b""
    for size in sizes:
        image = picture(name, size, size)
        if size == 256:
            data = png(image)
        else:
            colors = image.transpose(Image.Transpose.FLIP_TOP_BOTTOM).tobytes("raw", "BGRA")
            # Old programs use the mask that follows: one bit for each pixel, in rows of 32.
            clear = image.getchannel("A").point(lambda alpha: 255 * (alpha == 0)).convert("1")
            wide = Image.new("1", ((size + 31) // 32 * 32, size))
            wide.paste(clear.transpose(Image.Transpose.FLIP_TOP_BOTTOM))
            header = struct.pack("<IiiHHIIiiII", 40, size, size * 2, 1, 32, 0, 0, 0, 0, 0, 0)
            data = header + colors + wide.tobytes()
        offset = 6 + 16 * len(sizes) + len(body)
        entries += struct.pack("<BBBBHHII", size % 256, size % 256, 0, 0, 1, 32, len(data), offset)
        body += data
    return struct.pack("<HHH", 0, 1, len(sizes)) + entries + body


def icns(name: str) -> bytes:
    """A Mac icon. 16 and 32 are in the old format, since Macs misread PNGs there."""
    parts = b""
    for size, colors, mask in ((16, b"is32", b"s8mk"), (32, b"il32", b"l8mk")):
        *channels, alpha = picture(name, size, size).split()
        packed = b"".join(literal(channel.tobytes()) for channel in channels)
        for kind, data in ((colors, packed), (mask, alpha.tobytes())):
            parts += kind + struct.pack(">I", len(data) + 8) + data
    retina = ((b"ic11", 32), (b"ic12", 64), (b"ic13", 256), (b"ic14", 512), (b"ic10", 1024))
    for kind, size in ((b"ic07", 128), (b"ic08", 256), (b"ic09", 512), *retina):
        data = png(picture(name, size, size))
        parts += kind + struct.pack(">I", len(data) + 8) + data
    return b"icns" + struct.pack(">I", len(parts) + 8) + parts


def literal(data: bytes) -> bytes:
    """The old Mac format's packing, without making use of repeats."""
    runs = (data[start : start + 128] for start in range(0, len(data), 128))
    return b"".join(bytes([len(run) - 1]) + run for run in runs)


def gif(size: int) -> bytes:
    """The animation at 25 pictures a second, which a GIF's clock can show exactly."""
    count = round(SECONDS * 25)
    frames = [
        render(Drawing(animation(round(n * (FRAMES - 1) / (count - 1)))), size, size)
        for n in range(count)
    ]
    solid = [frame.convert("RGB") for frame in frames]
    sample = Image.new("RGB", (size, size * 5))
    for n in range(5):
        sample.paste(solid[(count - 1) * n // 4], (0, size * n))
    palette = sample.quantize(255, method=Image.Quantize.MEDIANCUT)
    # A GIF's pixel is there or not. The outline is the same in every picture.
    outside = frames[0].getchannel("A").point(lambda alpha: 255 * (alpha < 128)).convert("1")
    flat = []
    for frame in solid:
        indexed = frame.quantize(palette=palette, dither=Image.Dither.NONE)
        indexed.paste(255, mask=outside)
        flat.append(indexed)
    out = io.BytesIO()
    flat[0].save(
        out, "GIF", save_all=True, append_images=flat[1:], duration=40, loop=0, transparency=255
    )
    return out.getvalue()


def preview(name: str, background: str) -> bytes:
    """A drawing on a page of one color, for the README."""
    drawing = PICTURES[name]
    height = 240
    width = round(height * drawing.width / drawing.height)
    image = render(drawing, width, height)
    page = Image.new("RGBA", (width + 48, height + 48), background)
    page.alpha_composite(image, (24, 24))
    return png(page)


def everything() -> dict[str, bytes]:
    files = {f"svg/{name}.svg": drawing.svg().encode() for name, drawing in PICTURES.items()}
    files["svg/animated.svg"] = Drawing(animation()).svg().encode()
    for file, name, width, height in PNGS:
        files[f"files/{file}"] = png(picture(name, width, height))
    files["files/web/favicon.svg"] = files["svg/icon-bold.svg"]
    files["files/web/favicon.ico"] = ico("icon", (16, 32, 48))
    files["files/windows/ledfx.ico"] = ico("icon", ICO_SIZES)
    files["files/windows/uninstall.ico"] = ico("uninstall", ICO_SIZES)
    files["files/mac/ledfx.icns"] = icns("icon")
    for name in PREVIEWS:
        files[f"preview/{name}-on-light.png"] = preview(name, "#ffffff")
        files[f"preview/{name}-on-dark.png"] = preview(name, "#0d1117")
    files["files/animated/animated.svg"] = files["svg/animated.svg"]
    files["files/animated/animated-512.gif"] = gif(512)
    files["files/animated/animated-64.gif"] = gif(64)
    return files


def main() -> int:
    made = everything()
    there = {
        str(path.relative_to(ROOT).as_posix())
        for folder in ("svg", "files", "preview")
        for path in (ROOT / folder).rglob("*")
        if path.is_file()
    }
    changed = sorted(
        name
        for name, data in made.items()
        if name not in there or (ROOT / name).read_bytes() != data
    )
    extra = sorted(there - made.keys())
    for name in changed:
        print("differs:", name)
    for name in extra:
        print("not from here:", name)
    if "--check" in sys.argv:
        return int(bool(changed or extra))
    for name in changed:
        (ROOT / name).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / name).write_bytes(made[name])
    for name in extra:
        (ROOT / name).unlink()
    print(f"{len(made)} files, {len(changed)} written, {len(extra)} removed")
    return 0


if __name__ == "__main__":
    sys.exit(main())

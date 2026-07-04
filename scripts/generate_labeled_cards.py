#!/usr/bin/env python3
import json
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "assets" / "tarot" / "cards" / "final"
OUTPUT_DIR = ROOT / "assets" / "tarot" / "cards" / "named_zh"
DATA_PATH = ROOT / "data" / "tarot_cards.json"

FONT_CANDIDATES = [
    Path("/System/Library/Fonts/Hiragino Sans GB.ttc"),
    Path("/System/Library/Fonts/STHeiti Medium.ttc"),
    Path("/System/Library/Fonts/STHeiti Light.ttc"),
    Path("/System/Library/Fonts/Supplemental/Songti.ttc"),
    Path("/Library/Fonts/Arial Unicode.ttf"),
]


def find_font() -> Path:
    for font in FONT_CANDIDATES:
        if font.exists():
            return font
    raise FileNotFoundError("No Chinese-capable font found. Install a CJK font or update FONT_CANDIDATES.")


def text_size(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont) -> tuple[int, int]:
    left, top, right, bottom = draw.textbbox((0, 0), text, font=font, stroke_width=0)
    return right - left, bottom - top


def fit_font(font_path: Path, text: str, max_width: int, max_height: int, start_size: int) -> ImageFont.FreeTypeFont:
    size = start_size
    probe = Image.new("RGB", (10, 10))
    draw = ImageDraw.Draw(probe)
    while size >= 24:
        font = ImageFont.truetype(str(font_path), size=size)
        width, height = text_size(draw, text, font)
        if width <= max_width and height <= max_height:
            return font
        size -= 2
    return ImageFont.truetype(str(font_path), size=24)


def draw_centered_text(image: Image.Image, text: str, font_path: Path) -> None:
    draw = ImageDraw.Draw(image)
    width, height = image.size

    # Generated cards already contain a blank gold title plaque near the bottom.
    # These coordinates target that plaque proportionally across the small size variations.
    band_top = int(height * 0.887)
    band_bottom = int(height * 0.963)
    band_height = band_bottom - band_top
    max_text_width = int(width * 0.66)
    max_text_height = int(band_height * 0.72)
    font = fit_font(font_path, text, max_text_width, max_text_height, start_size=int(width * 0.07))

    text_width, text_height = text_size(draw, text, font)
    x = (width - text_width) / 2
    y = band_top + (band_height - text_height) / 2 - int(height * 0.004)

    # Dark ink with a soft pale highlight keeps Chinese readable on the gold plaque.
    draw.text((x + 1, y + 1), text, font=font, fill=(255, 238, 174), stroke_width=1, stroke_fill=(255, 238, 174))
    draw.text((x, y), text, font=font, fill=(66, 39, 18), stroke_width=1, stroke_fill=(31, 18, 8))


def main() -> None:
    cards = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    font_path = find_font()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    back_src = SOURCE_DIR / "card-back.png"
    if not back_src.exists():
        raise FileNotFoundError(back_src)
    shutil.copy2(back_src, OUTPUT_DIR / "card-back.png")

    missing = []
    for card in cards:
        source = SOURCE_DIR / f"{card['id']}.png"
        target = OUTPUT_DIR / f"{card['id']}.png"
        if not source.exists():
            missing.append(str(source))
            continue
        with Image.open(source) as image:
            output = image.convert("RGB")
            draw_centered_text(output, card["zh"], font_path)
            output.save(target, format="PNG", optimize=True)

    if missing:
        raise FileNotFoundError("Missing source cards:\n" + "\n".join(missing))

    print(f"Generated {len(cards) + 1} labeled assets in {OUTPUT_DIR}")
    print(f"Font: {font_path}")


if __name__ == "__main__":
    main()

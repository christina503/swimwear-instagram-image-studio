"""Export inspected artwork, optionally with exact quote typography; no API calls."""

import argparse
import hashlib
import json
import re
from pathlib import Path

from PIL import Image, ImageCms, ImageDraw, ImageFont, ImageOps


def rgb_srgb(image):
    profile = image.info.get("icc_profile")
    if "A" in image.getbands() or image.mode == "P":
        rgba = image.convert("RGBA")
        image = Image.new("RGB", rgba.size, "white")
        image.paste(rgba, mask=rgba.getchannel("A"))
    elif image.mode not in ("RGB", "CMYK", "LAB"):
        image = image.convert("RGB")
    if profile:
        import io

        image = ImageCms.profileToProfile(
            image, ImageCms.ImageCmsProfile(io.BytesIO(profile)),
            ImageCms.createProfile("sRGB"), outputMode="RGB"
        )
    else:
        image = image.convert("RGB")
    return image


def wrapped(draw, text, font, width):
    lines = []
    for paragraph in text.splitlines():
        line = ""
        for word in paragraph.split():
            candidate = f"{line} {word}".strip()
            if line and draw.textlength(candidate, font=font) > width:
                lines.append(line)
                line = word
            else:
                line = candidate
        lines.append(line)
    return "\n".join(lines)


def quote_overlay(image, text, font_path):
    text = text.strip()
    if not text:
        raise ValueError("Quote must not be empty")
    draw = ImageDraw.Draw(image)
    width, height = image.size
    # Keep the quiet quote compact and away from the frame edges.
    for size in range(int(width * 0.052), int(width * 0.022) - 1, -2):
        font = ImageFont.truetype(str(font_path), size)
        display = wrapped(draw, text, font, width * 0.80)
        spacing = max(4, size // 4)
        box = draw.multiline_textbbox((0, 0), display, font=font, spacing=spacing)
        if box[2] - box[0] <= width * 0.80 and box[3] - box[1] <= height * 0.32:
            x = (width - (box[2] - box[0])) / 2 - box[0]
            y = (height - (box[3] - box[1])) / 2 - box[1]
            shadow = max(1, width // 1500)
            draw.multiline_text((x + shadow, y + shadow), display, font=font,
                                fill=(25, 45, 48), spacing=spacing, align="center")
            draw.multiline_text((x, y), display, font=font, fill="white",
                                spacing=spacing, align="center")
            return
    raise ValueError("Quote cannot fit legibly; shorten it or choose another layout")


def export(input_path, out_dir, stem, square=False, allow_crop=False,
           quote=None, font_path=None):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", stem):
        raise ValueError("Stem must be a plain ASCII filename without an extension")
    if quote is not None and font_path is None:
        raise ValueError("An explicit font is required for exact quote typography")
    input_path, out_dir = Path(input_path), Path(out_dir)
    source_sha256 = hashlib.sha256(input_path.read_bytes()).hexdigest()
    targets = [out_dir / f"{stem}-master.png", out_dir / f"{stem}-instagram.jpg",
               out_dir / f"{stem}-export.json"]
    if any(path.exists() for path in targets):
        raise FileExistsError("Export exists; use a new stem or directory")
    master_size = (3840, 3840) if square else (3072, 3840)
    feed_size = (1080, 1080) if square else (1080, 1350)
    with Image.open(input_path) as source:
        original_size = source.size
        image = rgb_srgb(ImageOps.exif_transpose(source))
    oriented_size = image.size
    ratio = master_size[0] / master_size[1]
    difference = abs(image.width / image.height / ratio - 1)
    if difference > 0.01 and not allow_crop:
        raise ValueError("Aspect mismatch; reframe or explicitly use --allow-crop")
    # Crop only fractional rounding errors by default; larger changes need opt-in.
    if image.width / image.height > ratio:
        crop_width = round(image.height * ratio)
        left = (image.width - crop_width) // 2
        crop_box = (left, 0, left + crop_width, image.height)
    else:
        crop_height = round(image.width / ratio)
        top = (image.height - crop_height) // 2
        crop_box = (0, top, image.width, top + crop_height)
    image = image.crop(crop_box)
    effective_size = image.size
    image = image.resize(master_size, Image.Resampling.LANCZOS)
    if quote is not None:
        quote_overlay(image, quote, font_path)
    profile = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    manifest = {
        "input": str(input_path.resolve()), "source_size": original_size,
        "source_sha256": source_sha256,
        "oriented_size": oriented_size, "crop_box": crop_box,
        "effective_source_size": effective_size,
        "master_size": master_size, "feed_size": feed_size,
        "upscaled": any(a < b for a, b in zip(effective_size, master_size)),
        "native_4k_claim": False, "color_space": "sRGB",
        "provenance_policy": "preserve_original_do_not_remove_c2pa",
        "original_file_modified": False,
        "derivative_provenance_status": "not_verified_after_resize_or_transcode",
        "ai_generated_disclosure_required": True,
        "quote": quote, "font": str(font_path) if font_path else None,
        "visual_qa": "pending", "generation_route": "record separately in brief.json",
        "outputs": [str(path.resolve()) for path in targets[:2]],
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    image.save(targets[0], icc_profile=profile)
    image.resize(feed_size, Image.Resampling.LANCZOS).save(
        targets[1], quality=95, subsampling=0, icc_profile=profile
    )
    targets[2].write_text(json.dumps(manifest, ensure_ascii=False, indent=2),
                          encoding="utf-8")
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--out-dir", required=True, type=Path)
    parser.add_argument("--stem", default="post")
    parser.add_argument("--square", action="store_true")
    parser.add_argument("--allow-crop", action="store_true")
    parser.add_argument("--quote-file", type=Path)
    parser.add_argument("--font", type=Path)
    args = parser.parse_args()
    quote = args.quote_file.read_text(encoding="utf-8-sig") if args.quote_file else None
    result = export(args.input, args.out_dir, args.stem, args.square,
                    args.allow_crop, quote, args.font)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

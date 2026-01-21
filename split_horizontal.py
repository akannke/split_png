
#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path
from PIL import Image


def split_image(img: Image.Image, y: int) -> tuple[Image.Image, Image.Image]:
    w, h = img.size
    if y <= 0 or y >= h:
        raise ValueError(f"split y must be between 1 and h-1 (h={h}), got y={y}")
    top = img.crop((0, 0, w, y))
    bottom = img.crop((0, y, w, h))
    return top, bottom


def main():
    ap = argparse.ArgumentParser(description="Batch split PNG images horizontally at a fixed Y position.")
    ap.add_argument("input", type=Path, help="Input PNG file or directory")
    ap.add_argument("--out", type=Path, default=Path("out"), help="Output directory (default: out)")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--y", type=int, help="Split position in pixels from top (e.g., 800)")
    group.add_argument("--ratio", type=float, help="Split position as ratio from top (0.0-1.0), e.g., 0.5")
    ap.add_argument("--suffix-top", default="_top", help="Suffix for top image (default: _top)")
    ap.add_argument("--suffix-bottom", default="_bottom", help="Suffix for bottom image (default: _bottom)")
    ap.add_argument("--recursive", action="store_true", help="Recurse into subdirectories")
    args = ap.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)

    # collect files
    if args.input.is_file():
        files = [args.input]
        base_dir = args.input.parent
    else:
        base_dir = args.input
        pattern = "**/*.png" if args.recursive else "*.png"
        files = sorted(args.input.glob(pattern))

    if not files:
        raise SystemExit("No PNG files found.")

    for f in files:
        try:
            with Image.open(f) as im:
                im.load()
                # keep mode (RGBA etc.)
                w, h = im.size
                y = args.y if args.y is not None else int(round(h * args.ratio))
                top, bottom = split_image(im, y)

                rel = f.relative_to(base_dir) if f.is_relative_to(base_dir) else Path(f.name)
                out_dir = args.out / rel.parent
                out_dir.mkdir(parents=True, exist_ok=True)

                stem = f.stem
                top_path = out_dir / f"{stem}{args.suffix_top}.png"
                bottom_path = out_dir / f"{stem}{args.suffix_bottom}.png"

                top.save(top_path, format="PNG", optimize=True)
                bottom.save(bottom_path, format="PNG", optimize=True)

                print(f"[OK] {f} -> y={y} => {top_path.name}, {bottom_path.name}")

        except Exception as e:
            print(f"[NG] {f}: {e}")


if __name__ == "__main__":
    main()

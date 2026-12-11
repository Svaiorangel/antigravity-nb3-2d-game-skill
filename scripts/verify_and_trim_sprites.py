#!/usr/bin/env python3
"""Verify, tight-trim, slice, and compress Nano Banana 3 RGBA game sprites."""

from __future__ import annotations
import argparse, json, struct
from pathlib import Path
import numpy as np
from PIL import Image

def read_png_color_type(path: Path) -> int | None:
    raw = path.read_bytes()
    if len(raw) < 26 or raw[:8] != b"\x89PNG\r\n\x1a\n" or raw[12:16] != b"IHDR":
        return None
    return struct.unpack(">B", raw[25:26])[0]

def process_frame(rgba: Image.Image, name: str, out_dir: Path, alpha_threshold: int, min_transparent_ratio: float, export_webp: bool) -> dict:
    arr = np.asarray(rgba.convert("RGBA"), dtype=np.uint8)
    alpha = arr[:, :, 3]
    zero_alpha_ratio = float(np.sum(alpha == 0)) / float(alpha.size)
    if zero_alpha_ratio < min_transparent_ratio:
        raise ValueError(f"{name}: insufficient transparency ({zero_alpha_ratio:.1%})")
    cleaned = arr.copy()
    cleaned[alpha < alpha_threshold, 3] = 0
    ys, xs = np.where(cleaned[:, :, 3] >= alpha_threshold)
    if len(xs) == 0:
        raise ValueError(f"{name}: empty frame at alpha >= {alpha_threshold}")
    x0, x1, y0, y1 = int(xs.min()), int(xs.max()) + 1, int(ys.min()), int(ys.max()) + 1
    trimmed = Image.fromarray(cleaned[y0:y1, x0:x1], mode="RGBA")
    out_path = out_dir / f"{name}{'.webp' if export_webp else '.png'}"
    if export_webp:
        trimmed.save(out_path, format="WEBP", lossless=True, quality=100)
    else:
        trimmed.save(out_path, format="PNG", optimize=True)
    return {
        "name": name,
        "file": out_path.name,
        "size": [trimmed.width, trimmed.height],
        "footAnchor": [round(trimmed.width / 2.0, 2), trimmed.height],
        "transparentRatio": round(zero_alpha_ratio, 4),
    }

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("input", type=Path)
    p.add_argument("output_dir", type=Path)
    p.add_argument("--cols", type=int, default=1)
    p.add_argument("--rows", type=int, default=1)
    p.add_argument("--alpha-threshold", type=int, default=16)
    p.add_argument("--min-transparent-ratio", type=float, default=0.10)
    p.add_argument("--webp", action="store_true")
    args = p.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    files = [args.input] if args.input.is_file() else sorted(x for x in args.input.iterdir() if x.suffix.lower() in {".png", ".webp"})
    manifest = []
    for f in files:
        if f.suffix.lower() == ".png" and read_png_color_type(f) != 6:
            raise ValueError(f"{f.name}: expected PNG color_type 6 (RGBA)")
        img = Image.open(f).convert("RGBA")
        if args.cols <= 1 and args.rows <= 1:
            manifest.append(process_frame(img, f.stem, args.output_dir, args.alpha_threshold, args.min_transparent_ratio, args.webp))
        else:
            cw, ch = img.width // args.cols, img.height // args.rows
            idx = 0
            for r in range(args.rows):
                for c in range(args.cols):
                    cell = img.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch))
                    manifest.append(process_frame(cell, f"{f.stem}_{idx:02d}", args.output_dir, args.alpha_threshold, args.min_transparent_ratio, args.webp))
                    idx =+= 1
    (args.output_dir / "sprite_manifest.json").write_text(json.dumps({"sprites": manifest}, indent=2), encoding="utf-8")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Extract Unity AssetBundle Sprite records into independent PNG files."""
import argparse
import hashlib
import json
import re
from pathlib import Path

import UnityPy
from PIL import Image, ImageDraw


def safe_name(value):
    return (re.sub(r"[^A-Za-z0-9_.-]", "_", str(value)).strip("._")[:110]
            or "unnamed")


def extract(bundle, dest, preview=False):
    dest.mkdir(parents=True, exist_ok=True)
    manifest = {
        "source": str(bundle),
        "sha256": hashlib.sha256(bundle.read_bytes()).hexdigest(),
        "sprites": [], "errors": []
    }
    try:
        env = UnityPy.load(str(bundle))
        for obj in env.objects:
            if obj.type.name != "Sprite":
                continue
            try:
                sprite = obj.read()
                name = sprite.m_Name
                filename = safe_name(name) + ".png"
                if (dest / filename).exists():
                    filename = safe_name(name) + "_" + str(obj.path_id) + ".png"
                image = sprite.image.convert("RGBA")
                image.save(dest / filename)
                pivot = getattr(sprite, "m_Pivot", None)
                manifest["sprites"].append({
                    "name": str(name), "file": filename, "path_id": str(obj.path_id),
                    "width": image.width, "height": image.height,
                    "pivot": None if pivot is None else {
                        "x": float(pivot.x), "y": float(pivot.y)}
                })
            except Exception as exc:
                manifest["errors"].append({
                    "path_id": str(obj.path_id), "error": str(exc)})
    except Exception as exc:
        manifest["errors"].append({"bundle": str(exc)})
    manifest["status"] = "ok" if manifest["sprites"] and not manifest["errors"] else "fail"
    (dest / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf8")
    if preview and manifest["sprites"]:
        make_preview(dest, manifest["sprites"])
    return manifest


def make_preview(dest, sprites):
    # Contact sheet of separated sprite pieces, not a complete character animation.
    sample = sprites[:24]
    cols, cw, ch = 4, 150, 155
    canvas = Image.new("RGB", (cols*cw, 34 + ((len(sample)+cols-1)//cols)*ch), (30, 34, 42))
    pen = ImageDraw.Draw(canvas)
    pen.text((10, 10), "Original independent sprites - no recomposition", fill="white")
    for i, entry in enumerate(sample):
        x, y = (i%cols)*cw, 34+(i//cols)*ch
        pen.rectangle((x+5,y+5,x+cw-5,y+125), fill=(55,62,70))
        with Image.open(dest / entry["file"]) as f:
            im = f.convert("RGBA")
        im.thumbnail((cw-18, 108), Image.Resampling.LANCZOS)
        canvas.paste(im, (x+(cw-im.width)//2,y+10+(108-im.height)//2), im)
        pen.text((x+8,y+132), entry["name"][:21], fill=(220,224,230))
    canvas.save(dest / "preview.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    if args.input.is_file():
        inputs = [args.input] if args.input.suffix.lower() == ".unity3d" else []
    elif args.input.is_dir():
        inputs = sorted(p for p in args.input.rglob("*") if p.is_file() and p.suffix.lower()==".unity3d")
    else:
        inputs = []
    if not inputs:
        parser.error("No .unity3d files found")
    result = []
    for p in inputs:
        relative = p.relative_to(args.input) if args.input.is_dir() else Path(p.name)
        folder = args.output / relative.with_suffix("")
        manifest = extract(p, folder, args.preview)
        result.append({"bundle": str(p), "sprites": len(manifest["sprites"]), "status":manifest["status"]})
    print(json.dumps(result))
    return 0 if all(r["status"] == "ok" for r in result) else 1


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Render a badges sheet PNG from a my_achievements JSON. Cross-platform (Windows/macOS/Linux)."""
import json, sys, urllib.request, urllib.parse
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def load_font(size, bold=False):
    cands = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
             "arialbd.ttf" if bold else "arial.ttf",
             "segoeuib.ttf" if bold else "segoeui.ttf"]
    for name in cands:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()

def load_data(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, dict) and data.get("result"):
        data = data["result"]
    if isinstance(data, dict) and data.get("content"):
        data = json.loads(data["content"][0]["text"])
    return data

ASSETS = Path(__file__).resolve().parent.parent / "assets"

def fetch_image(url):
    u = urllib.parse.urlparse(url)
    if u.scheme != "https" or u.hostname != "acrho.run":
        raise ValueError("URL non prise en charge")
    # Vignette embarquée dans le plugin : évite un accès réseau à acrho.run.
    local = ASSETS / Path(u.path).name
    if local.is_file():
        return Image.open(local).convert("RGBA")
    with urllib.request.urlopen(url, timeout=30) as r:
        return Image.open(BytesIO(r.read())).convert("RGBA")

def main():
    if len(sys.argv) != 3:
        print("usage: render-badges.py <input.json> <output.png>", file=sys.stderr); sys.exit(2)
    data = load_data(sys.argv[1])
    items = [it for it in (data.get("items") or []) if it.get("unlocked") is True]
    if not items:
        print("Aucun succès débloqué.", file=sys.stderr); sys.exit(1)
    cols = min(4, len(items)); rows = (len(items) + cols - 1) // cols
    tileW, tileH, header = 240, 216, 64
    canvas = Image.new("RGB", (cols * tileW, header + rows * tileH), (19, 26, 40))
    draw = ImageDraw.Draw(canvas)
    title_font = load_font(19, bold=True); label_font = load_font(12)
    draw.text((16, 14), "Succès ACRHO", font=title_font, fill=(255, 255, 255))
    failed = []
    for i, item in enumerate(items):
        x = (i % cols) * tileW; y = header + (i // cols) * tileH
        draw.rectangle([x + 5, y + 5, x + tileW - 5, y + tileH - 5], fill=(35, 47, 65))
        try:
            img = fetch_image(item["imageUrl"])
            scale = min(140.0 / img.width, 140.0 / img.height)
            w, h = int(img.width * scale), int(img.height * scale)
            img = img.resize((w, h), Image.Resampling.LANCZOS)
            canvas.paste(img, (x + (tileW - w) // 2, y + 10 + (140 - h) // 2), img)
        except Exception:
            failed.append(item.get("title", "?"))
        draw.text((x + 120, y + 180), str(item.get("title", "")), font=label_font, fill=(255, 255, 255), anchor="mm")
    out = Path(sys.argv[2]); out.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out, "PNG")
    if failed:
        print("Images indisponibles : " + ", ".join(failed), file=sys.stderr)
    print(out)

if __name__ == "__main__":
    main()
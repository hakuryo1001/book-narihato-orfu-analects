#!/usr/bin/env python3
"""Render pics/goetsu-flag-ink.svg to out/goetsu-flag-ink.pdf for XeLaTeX."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

BOOK = Path(__file__).resolve().parents[1]
SVG = BOOK / "pics" / "goetsu-flag-ink.svg"
OUT = BOOK / "out" / "goetsu-flag-ink.pdf"
SIZE = 2048


def render_with_qlmanage(svg: Path, png: Path) -> None:
    qlmanage = shutil.which("qlmanage")
    if not qlmanage:
        raise SystemExit("qlmanage is required to rasterize the ink flag SVG")
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(
            [qlmanage, "-t", "-s", str(SIZE), "-o", tmp, str(svg)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        produced = Path(tmp) / f"{svg.name}.png"
        if not produced.exists():
            matches = list(Path(tmp).glob("*.png"))
            if not matches:
                raise SystemExit(f"qlmanage did not write a PNG for {svg}")
            produced = matches[0]
        shutil.copy2(produced, png)


def png_to_pdf(png: Path, pdf: Path) -> None:
    image = Image.open(png).convert("RGBA")
    background = Image.new("RGB", image.size, (255, 255, 255))
    background.paste(image, mask=image.split()[-1])
    pdf.parent.mkdir(parents=True, exist_ok=True)
    background.save(pdf, "PDF", resolution=300.0)


def main() -> int:
    if not SVG.exists():
        raise SystemExit(f"Missing {SVG}")
    with tempfile.TemporaryDirectory() as tmp:
        png = Path(tmp) / "goetsu-flag-ink.png"
        render_with_qlmanage(SVG, png)
        png_to_pdf(png, OUT)
    print(f"Wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Makes the web's fonts from the app's: only the letters European languages use, as WOFF2, about a fifth of the size.

    pip install fonttools brotli
    python3 tools/site/fonts.py

Run it when a font in core/designsystem changes and commit site/fonts. The builder only copies the result, so it
still needs nothing but the standard library."""

from pathlib import Path

from fontTools import subset

ROOT = Path(__file__).resolve().parents[2]
FONTS = ROOT / "core" / "designsystem" / "src" / "commonMain" / "composeResources" / "font"
OUT = ROOT / "site" / "fonts"
UNICODES = "U+0020-007E,U+00A0-017F,U+2010-2027,U+2030,U+2032-2033,U+2039-203A,U+20AC,U+2122,U+2190-2193,U+2212"

OUT.mkdir(exist_ok=True)
for source in sorted(FONTS.glob("*.ttf")):
    target = OUT / f"{source.stem}.woff2"
    subset.main([
        str(source), f"--unicodes={UNICODES}", "--layout-features=*", "--flavor=woff2", f"--output-file={target}",
    ])
    print(f"{target.name}: {source.stat().st_size // 1024} KB -> {target.stat().st_size // 1024} KB")

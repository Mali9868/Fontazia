"""Inspect a Hebrew font or compare a TTF and its WOFF2 export. Requires fontTools and Brotli for WOFF2."""
import argparse
import unicodedata
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import DecomposingRecordingPen

p = argparse.ArgumentParser()
p.add_argument("fonts", nargs="+", type=Path)
p.add_argument("--text", default="", help="Extra required characters")
p.add_argument("--subset", action="store_true", help="Check only the supplied text")
a = p.parse_args()
if a.subset and not a.text.strip():
    p.error("Supply sample text for the subset")
required = set(a.text) | (set() if a.subset else set(map(chr, range(0x5d0,0x5eb))) | {" "})
failed = False
baseline = None
baseline_paths = {}
for path in a.fonts:
    with TTFont(path) as font:
        cmap = font.getBestCmap() or {}
        glyphs = font.getGlyphSet()
        os2 = font["OS/2"]
        print(path.name, font["name"].getDebugName(4), os2.usWeightClass, font.flavor,
              "GPOS", "GPOS" in font)
        metrics = {}
        for ch in sorted(required):
            if ch in "\n\r\t":
                continue
            name = cmap.get(ord(ch))
            if not name or name == ".notdef" or name not in glyphs:
                print("Missing", repr(ch), hex(ord(ch)))
                failed = True
                continue
            pen = BoundsPen(glyphs)
            glyphs[name].draw(pen)
            if len(a.fonts) > 1:
                outline = DecomposingRecordingPen(glyphs)
                glyphs[name].draw(outline)
                if baseline is None:
                    baseline_paths[ch] = outline.value
                elif ch in baseline_paths and outline.value != baseline_paths[ch]:
                    print("Export outline commands differ", repr(ch), hex(ord(ch)))
                    failed = True
            width = glyphs[name].width
            metrics[ch] = width, pen.bounds
            mark = unicodedata.category(ch) == "Mn"
            empty = not pen.bounds or pen.bounds[0] >= pen.bounds[2] or pen.bounds[1] >= pen.bounds[3]
            if (not ch.isspace() and empty) or (not mark and width <= 0) or (mark and width != 0):
                print("Check ink or advance", repr(ch))
                failed = True
            if pen.bounds and (pen.bounds[1] < -os2.usWinDescent or pen.bounds[3] > os2.usWinAscent):
                print("Review vertical bounds", repr(ch))
        signature = font["head"].unitsPerEm, os2.usWeightClass, metrics
        if baseline is not None and baseline != signature:
            print("Export metrics or bounds differ")
            failed = True
        baseline = signature
raise SystemExit(int(failed))

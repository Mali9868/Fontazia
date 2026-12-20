"""Compile original static Hebrew SVG paths (font units, y up) to TrueType."""
import argparse
import json
from pathlib import Path
import re
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.svgLib.path import parse_path
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.ttLib import TTFont


def build(data, target, web=True):
    family = data["family"].strip()
    style = data["style"].strip()
    weight = int(data["weight"])
    ps = data["postscript"]
    if not family or not style or not re.fullmatch(r"[A-Za-z][A-Za-z0-9-]{1,62}", ps):
        raise ValueError("Provide a family, style and unique ASCII PostScript name")
    if weight not in range(1,1001):
        raise ValueError("Invalid weight")
    upm = int(data.get("upm", 1000))
    asc, desc = data.get("ascender", 900), data.get("descender", -250)
    if not 0 < asc or desc >= 0:
        raise ValueError("Check vertical metrics")
    glyphs, cmap, metrics = {}, {}, {}
    source = data["glyphs"]
    if " " not in source or len(source)<2:
        raise ValueError("Supply space and at least one other glyph")
    top, bottom = asc, desc
    for char,(width,d) in {".notdef":[560,"M50 0V600H510V0Z M110 60H450V540H110Z"], **source}.items():
        if char != ".notdef":
            name = "uni%04X"%ord(char) if ord(char)<=65535 else "u%X"%ord(char)
            cmap[ord(char)] = name
        else:
            name = char
        if not isinstance(width,int) or width<0 or (char==" " and not width):
            raise ValueError("Invalid advance for "+char)
        pen = TTGlyphPen(None)
        if d:
            if not d.rstrip().lower().endswith("z"):
                raise ValueError("Close contours for "+char)
            parse_path(d, Cu2QuPen(pen, max_err=upm/1500))
        glyph = glyphs[name] = pen.glyph()
        glyph.recalcBounds(None)
        if not glyph.numberOfContours and not char.isspace():
            raise ValueError("Empty outline for "+char)
        bounds = BoundsPen(None)
        glyph.draw(bounds, None)
        left = 0
        if bounds.bounds:
            left = round(bounds.bounds[0])
            top = max(top,glyph.yMax)
            bottom = min(bottom,glyph.yMin)
        metrics[name] = (width,left)
    fb = FontBuilder(upm, isTTF=True)
    fb.setupGlyphOrder(list(glyphs))
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=asc, descent=desc)
    version = data.get("version","1.000")
    group = family if style in ("Regular","Bold") else family+" "+style
    bold = style == "Bold"
    fb.setupNameTable(dict(familyName=group,styleName="Bold" if bold else "Regular",
                           typographicFamily=family,typographicSubfamily=style,
                           fullName=family+" "+style, psName=ps,
                           uniqueFontIdentifier=ps+"-"+version,version="Version "+version))
    fb.setupOS2(sTypoAscender=asc,sTypoDescender=desc,sTypoLineGap=0,
                usWinAscent=top,usWinDescent=-bottom,usWeightClass=weight,
                fsSelection=32 if bold else 64)
    fb.font["head"].macStyle = int(bold)
    fb.font["head"].fontRevision = float(version)
    fb.setupPost()
    fb.setupMaxp()
    if data.get("features"):
        features = data["features"]
        if re.search(r"\binclude\b",features,re.I):
            raise ValueError("Use inline features only")
        addOpenTypeFeaturesFromString(fb.font,features)
    target.mkdir(exist_ok=True, parents=True)
    ttf = target / (ps+".ttf")
    woff = ttf.with_suffix(".woff2")
    if ttf.exists() or (web and woff.exists()):
        raise FileExistsError("Choose a fresh version directory")
    fb.save(ttf)
    with TTFont(ttf) as font:
        print(ttf)
        if web:
            font.flavor="woff2"
            font.save(woff)
            with TTFont(woff) as check:
                if check.getBestCmap()!=font.getBestCmap():
                    raise ValueError("Check WOFF2 mapping")
            print(woff)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("directory",type=Path)
    p.add_argument("--ttf-only",action="store_true")
    a=p.parse_args()
    build(json.loads(a.source.read_text(encoding="utf8")),a.directory,not a.ttf_only)

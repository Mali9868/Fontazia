"""Make two anonymous Hebrew specimen cards and a separate private key."""
import argparse
from io import BytesIO
import json
from pathlib import Path
import random
import re
from statistics import median
import unicodedata

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont, features

RTL = dict(direction="rtl", language="he", anchor="rs")
WIDTH, MARGIN, GAP = 1440, 90, 64
INK = "#151515"
MUTED = "#515766"


def words(sample):
    return set(re.findall(r"[א-ת]+", unicodedata.normalize("NFD", sample)
                          .translate(dict.fromkeys(range(0x591, 0x5be)))))


def read_face(path, samples):
    with TTFont(path) as f:
        if "fvar" in f:
            raise ValueError("Use a static instance for each direction")
        cmap = f.getBestCmap() or {}
        missing = {c for c in "".join(samples) if f.getGlyphID(cmap.get(ord(c), ".notdef")) == 0}
        if missing:
            raise ValueError(f"{path.name} lacks {sorted(missing)}")
        name = f["name"].getDebugName(4) or path.stem
        f.flavor = None
        stream = BytesIO()
        f.save(stream)
        return name, stream.getvalue()


def load(raw, px):
    return ImageFont.truetype(BytesIO(raw), px, layout_engine=ImageFont.Layout.RAQM)


def measure(face, lines):
    # Estimate Hebrew body height from shared full-height letters.
    chars = sorted(set("".join(lines)) & set("אבגדהוזחטכמםנסעפצרשת"))
    if not chars:
        raise ValueError("Include full-height Hebrew letters in the samples")
    f = load(face, 240)
    if "ם" in chars:
        # A short serif rising from the roof should not shrink an entire sample.
        mask = f.getmask("ם", direction="rtl", language="he")
        width, _ = mask.size
        pixels = bytes(mask)
        if width and pixels:
            sums = [sum(pixels[y:y+width]) for y in range(0, len(pixels), width)]
            threshold = max(sums) * 0.4
            body = [i for i, total in enumerate(sums) if total >= threshold]
            if threshold > 0 and body[-1] - body[0] >= len(sums) * 0.65:
                return 240 / (body[-1] - body[0] + 1)
    height = median(f.getbbox(ch, **RTL)[3] - f.getbbox(ch, **RTL)[1] for ch in chars)
    if height < 12:
        raise ValueError("Empty Hebrew letterforms")
    return 240 / height


def layout(raw, samples):
    factors = [measure(face, samples) for face in raw]
    for height in range(104, 30, -2):
        fonts = [load(face, round(height * factor)) for face, factor in zip(raw, factors)]
        boxes = [font.getbbox(s, **RTL) for font in fonts for s in samples]
        left = min(b[0] for b in boxes)
        right = max(b[2] for b in boxes)
        if right - left <= WIDTH - 2 * MARGIN - 140:
            top = min(b[1] for b in boxes)
            bottom = max(b[3] for b in boxes)
            return fonts, WIDTH - MARGIN - right, -top, bottom - top
    raise ValueError("Use shorter lines for a legible comparison")


def card(order, labels, text, title, instruction, footer, ui, geometry):
    fonts, x, ascent, ink = geometry
    row = ink + 2 * GAP
    page = Image.new("RGB", (WIDTH, 220 + row * len(order) + 112), "white")
    draw = ImageDraw.Draw(page)
    def caption(y, value, size, color=INK):
        font = load(ui, size)
        draw.text((WIDTH - MARGIN, y), value, fill=color, font=font, **RTL)
    caption(98, title, 52)
    caption(165, instruction, 33, MUTED)
    for i, idx in enumerate(order):
        y = 220 + row * i
        draw.line((MARGIN, y, WIDTH - MARGIN, y), fill="#D6D8DF", width=2)
        draw.text((MARGIN + 30, y + row // 2), labels[i], font=load(ui, 39),
                  anchor="mm", fill=MUTED)
        draw.text((x, y + GAP + ascent), text, font=fonts[idx], fill=INK, **RTL)
    y = 220 + row * len(order)
    draw.line((MARGIN, y, WIDTH - MARGIN, y), fill="#D6D8DF", width=2)
    caption(y + 69, footer, 30, MUTED)
    return page


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path, help="New directory for this test")
    p.add_argument("fonts", type=Path, nargs="+")
    p.add_argument("--ui", type=Path, required=True, help="Neutral Hebrew font for instructions")
    p.add_argument("--text", required=True)
    p.add_argument("--holdout", required=True)
    a = p.parse_args()
    if not features.check("raqm"):
        p.error("Pillow with libraqm is required for RTL rendering")
    if not 2 <= len(a.fonts) <= 5:
        p.error("Choose two to five different static designs")
    samples = [a.text.strip(), a.holdout.strip()]
    if any(not words(s) or not s.isprintable() for s in samples) or words(samples[0]) & words(samples[1]):
        p.error("Use two short Hebrew lines with different words")
    titles = ["איזה גופן ייכנס לפרויקט שלך?", "איפה הגופן שבחרת?"]
    hints = ["מה גרם לך לבחור בו ומה היה גורם לך לוותר עליו?", "מה זיהית בצורת האותיות או בקצב המילים?"]
    footers = ["אם אף גופן לא מתאים, אפשר לומר זאת", "גם ״לא זיהיתי״ היא תשובה"]
    labels = ["12345"[:len(a.fonts)], "אבגדה"[:len(a.fonts)]]
    _, ui = read_face(a.ui, titles + hints + footers + labels)
    faces = [read_face(path, samples) for path in a.fonts]
    geometry = layout([raw for _, raw in faces], samples)
    for sample in samples:
        masks = [font.getmask(sample, direction="rtl", language="he") for font in geometry[0]]
        if len({(m.size, bytes(m)) for m in masks}) != len(faces):
            p.error("Two samples render identically. Use distinct designs or more revealing words")
    rng = random.SystemRandom()
    orders = [rng.sample(range(len(faces)), len(faces)) for _ in samples]
    key = {}
    pages = []
    for i, order in enumerate(orders):
        pages.append(card(order, labels[i], samples[i], titles[i], hints[i], footers[i], ui, geometry))
    for num, idx in enumerate(orders[0]):
        key[labels[0][num]] = dict(name=faces[idx][0], input=idx+1,
                                   match=labels[1][orders[1].index(idx)])
    a.output.mkdir(parents=True, exist_ok=False)
    for i, page in enumerate(pages, 1):
        page.save(a.output / f"round-{i}.png")
    (a.output / "private-key.json").write_text(
        json.dumps(key, ensure_ascii=False, indent=2) + "\n", encoding="utf8")


if __name__ == "__main__":
    main()

"""Make a standalone comparison of local, embeddable static fonts."""
import argparse, base64, json, random
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.recordingPen import DecomposingRecordingPen


def inspect(path):
    with TTFont(path) as f:
        if "fvar" in f:
            raise ValueError("Use a static instance for each comparison")
        font_type=f.flavor or ("otf" if f.sfntVersion=="OTTO" else "ttf")
        cmap={chr(c):g for c,g in (f.getBestCmap() or {}).items() if g!=".notdef"}
        gs=f.getGlyphSet()
        shapes={}
        for c, name in cmap.items():
            if not (0x5d0<=ord(c)<=0x5ea or c.isascii() and c.isalnum()):
                continue
            pen=DecomposingRecordingPen(gs)
            gs[name].draw(pen)
            svg=SVGPathPen(gs)
            pen.replay(svg)
            nodes=[]
            for op,pts in pen.value:
                for i,pt in enumerate(pts):
                    if pt is not None:
                        nodes.append([*pt,int(i==len(pts)-1)])
            if nodes:
                shapes[c]=dict(d=svg.getCommands(),nodes=nodes,w=gs[name].width)
        return dict(name=f["name"].getDebugName(4) or path.stem,weight=f["OS/2"].usWeightClass,
                    chars="".join(cmap),shapes=shapes,upm=f["head"].unitsPerEm,
                    uri="data:font/"+font_type+";base64,"+base64.b64encode(path.read_bytes()).decode())


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("html",type=Path)
    p.add_argument("fonts",type=Path,nargs="+")
    p.add_argument("--title",default="השוואת גופנים")
    p.add_argument("--text",default="מילים שעושות רושם")
    p.add_argument("--copy",default="בבוקר פתחתי את החלון. האור נכנס בין התריסים ונפל על המחברת שעל השולחן. כתבתי כמה מילים, עצרתי לרגע וקראתי אותן שוב.")
    p.add_argument("--extra", default="", help="Optional line for additional characters or mixed scripts")
    p.add_argument("--blind", action="store_true", help="Shuffle once and hide names until revealed")
    p.add_argument("--holdout", default="", help="Unseen words to switch to after the first comparison")
    a=p.parse_args()
    faces = [inspect(path) for path in a.fonts]
    if a.blind:
        if len(faces) < 2:
            p.error("--blind requires at least two designs")
        if not a.text.strip() or not a.holdout.strip():
            p.error("--blind requires sample text and --holdout words")
        if set(a.text.split()) & set(a.holdout.split()):
            p.error("Choose new words for --holdout")
        for face in faces:
            missing = set(a.text + a.holdout) - set(face["chars"]) - set("\r\n\t")
            if missing:
                p.error(f"{face['name']} lacks sample characters: {sorted(missing)}")
        random.SystemRandom().shuffle(faces)
    payload=dict(title=a.title,text=a.text,copy=a.copy,extra=a.extra,
                 blind=a.blind,holdout=a.holdout,faces=faces)
    template=(Path(__file__).resolve().parents[1]/"templates"/"proof.html").read_text(encoding="utf8")
    with a.html.open("x",encoding="utf8") as out:
        out.write(template.replace("/*DATA*/",json.dumps(payload,ensure_ascii=True).replace("<","\\u003c")))

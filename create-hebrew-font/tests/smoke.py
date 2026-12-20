"""Run fast local checks using drawn fixtures only."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import sys

scripts = Path(__file__).resolve().parents[1]/"scripts"


def call(script,*args,ok=True):
    proc=run([sys.executable,str(scripts/script),*map(str,args)],capture_output=True,text=True)
    assert (proc.returncode==0)==ok, (proc.stdout,proc.stderr)
    return proc.stdout+proc.stderr


with TemporaryDirectory() as tmp:
    root=Path(tmp)
    source=root/"test.json"
    data={"family":"Studio QA","style":"Regular","postscript":"StudioQA-Regular","weight":400,
          "glyphs":{" ":[250,""],"ו":[210,"M55 0V600H103C145 600 155 565 155 535V0Z"],
                    "י":[215,"M52 340V600H100Q150 600 150 550V340Z"]},
          "features":"languagesystem DFLT dflt; languagesystem hebr dflt; feature kern { pos uni05D5 uni05D9 -10; } kern;"}
    source.write_text(json.dumps(data))
    call("build_font.py",source,root)
    fonts=[root/("StudioQA-Regular."+ext) for ext in ("ttf","woff2")]
    assert "GPOS True" in call("check_font.py",*fonts,"--subset","--text","ו י")
    assert "Missing" in call("check_font.py",*fonts,ok=False)
    assert "FileExistsError" in call("build_font.py",source,root,ok=False)
    proof=root/"proof.html"
    call("proof.py",proof,*fonts,"--text","</script>וי")
    html=proof.read_text(encoding="utf8")
    assert html.count("</script>")==1 and "data:font/woff2" in html and '"nodes": [[' in html
    def payload(page):
        return json.JSONDecoder().raw_decode(page.split("const data=",1)[1])[0]
    assert payload(html)["extra"] == ""
    custom=root/"custom.html"
    call("proof.py",custom,*fonts,"--extra","אבג ABC 0123")
    assert payload(custom.read_text(encoding="utf8"))["extra"] == "אבג ABC 0123"
    anon=root/"blind.html"
    call("proof.py",anon,*fonts,"--blind","--text","וי","--holdout","יו")
    staged=payload(anon.read_text(encoding="utf8"))
    assert staged["blind"] and staged["holdout"]=="יו" and len(staged["faces"])==2
    invalid=root/"invalid.html"
    for holdout in ("", "וי", "וא"):
        call("proof.py",invalid,*fonts,"--blind","--text","וי","--holdout",holdout,ok=False)
        assert not invalid.exists()
    call("proof.py",invalid,fonts[0],"--blind","--text","וי","--holdout","יו",ok=False)
    # Move an interior control point without changing advance or bounds.
    original=data["glyphs"]["ו"][1]
    data["glyphs"]["ו"][1]=original.replace("C145", "C130")
    source.write_text(json.dumps(data))
    call("build_font.py",source,root/"curve","--ttf-only")
    result=call("check_font.py",fonts[0],root/"curve"/fonts[0].name,"--subset","--text","וי",ok=False)
    assert "outline commands differ" in result and "metrics or bounds differ" not in result
    data["glyphs"]["ו"][1]=original
    data["glyphs"]["ו"][0]+=20
    source.write_text(json.dumps(data))
    call("build_font.py",source,root/"new","--ttf-only")
    assert "differ" in call("check_font.py",fonts[0],root/"new"/fonts[0].name,"--subset","--text","וי",ok=False)
print("Font exports, coverage, metrics, outlines, protection and HTML passed")

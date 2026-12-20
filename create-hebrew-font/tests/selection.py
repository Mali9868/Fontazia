"""Exercise blind cards. Pass a local neutral Hebrew UI font as the only argument."""
import json
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory

from PIL import Image

scripts = Path(__file__).resolve().parents[1] / "scripts"
ui = Path(sys.argv[1]).resolve()


def call(script, *args, ok=True):
    result = run([sys.executable, str(scripts / script), *map(str, args)],
                 text=True, capture_output=True)
    assert (result.returncode == 0) == ok, result.stderr
    return result.stderr


with TemporaryDirectory() as tmp:
    root = Path(tmp)
    fonts = []
    for i, inset in enumerate([60, 155, 220]):
        name = f"Card{i}"
        data = {"family":name, "style":"Regular", "weight":400,
                "postscript":name+"-Regular",
                "glyphs":{" ":[250, ""], "ו":[200, "M50 0V600H150V0Z"],
                          "ם":[600, f"M40 0V600H560V0Z M{inset} 60H500V540H{inset}Z"]}}
        path = root/(name+".json")
        path.write_text(json.dumps(data))
        call("build_font.py", path, root)
        fonts.append(root/(name+"-Regular.ttf"))

    def compare(dest, inputs, holdout="ום", ok=True):
        return call("designer_test.py", dest, *inputs, "--ui", ui, "--text", "םו",
                    "--holdout", holdout, ok=ok)

    dest = root/"test"
    compare(dest, fonts)
    key = json.loads((dest/"private-key.json").read_text(encoding="utf8"))
    assert set(key) == set("123")
    assert {v["match"] for v in key.values()} == set("אבג")
    assert {v["input"] for v in key.values()} == {1,2,3}
    areas = []
    for i in (1,2):
        with Image.open(dest/f"round-{i}.png") as page:
            assert page.width == 1440 and not page.info
            row = (page.height - 332)//3
            areas.append([page.crop((220,221+j*row,1400,220+(j+1)*row))
                          .convert("L").histogram()[21] for j in range(3)])
    assert len(set(areas[0])) == 3 and min(areas[0]) > 0
    for n, entry in key.items():
        assert areas[0][int(n)-1] == areas[1]["אבג".index(entry["match"])]
    assert "FileExistsError" in compare(dest, fonts, ok=False)
    invalid = root/"invalid"
    assert "different words" in compare(invalid, fonts, "םו", ok=False)
    assert "lacks" in compare(invalid, fonts, "א", ok=False)
    assert "identically" in compare(invalid, [fonts[0],fonts[0].with_suffix(".woff2")], ok=False)
    assert not invalid.exists()
print("Blind cards, mapping, coverage, duplicate and overwrite checks passed")

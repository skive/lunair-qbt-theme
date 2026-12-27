"""Verify every formatted percentage and samples of other numeric content."""

from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont

root = Path(__file__).resolve().parent


def check_names(face):
    family = "QBT Lunair " + face
    stem = family.replace(" ", "")
    with TTFont(root / (stem + ".ttf")) as tt:
        table = tt["name"]
        for name_id, expected in ((1, family), (4, family), (6, stem + "-Regular")):
            records = [r.toUnicode() for r in table.names if r.nameID == name_id]
            assert records and all(n == expected for n in records), (name_id, records)
        assert table.getDebugName(3).startswith(family + " ")
    sheet = "light/overrides.qss" if face == "Light Gauges" else "dark/stylesheet.qss"
    assert f'"{family}"' in (root.parent / sheet).read_text(encoding="utf-8")
    print(family, "OK")


def check(face):
    path = root / ("QBTLunair" + face.replace(" ", "") + ".ttf")
    shape_font = hb.Font(hb.Face(path.read_bytes()))
    tt = TTFont(path)

    def glyphs(text, features=True):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(shape_font, buf, {"rlig": features})
        return [tt.getGlyphName(g.codepoint) for g in buf.glyph_infos]

    for sep in (",", "."):
        for k in range(1001):
            n, dec = divmod(k, 10)
            input_text = f"{n}{sep}{dec}%"
            expected = (
                glyphs(str(n) + "%", False) if face == "Values" else [f"gauge{n}"]
            )
            assert glyphs(input_text) == expected, (
                input_text,
                glyphs(input_text),
                expected,
            )
            assert glyphs(input_text + ".") == glyphs(input_text + ".", False)
            assert glyphs("_" + input_text) == glyphs("_" + input_text, False)
        for text in [
            "192.0.2.2",
            "10.11.2026",
            "5.2.3",
            "1.75",
            "5,3",
            "0,0 ",
            "51,12%",
            "3,9%.",
            "[22,4%]",
            "4 [59]",
            "20,1% - 33.2%",
            " 12.9%",
            "52,0%_",
            "1.2.3.4%",
        ]:
            assert glyphs(text) == glyphs(text, False), (text, glyphs(text))
    if face.endswith("Gauges"):
        layers = tt["COLR"].ColorLayers
        assert sum(g.startswith("gauge") for g in layers) == 101
        for n in range(101):
            names = [layer.name for layer in layers["gauge" + str(n)]]
            assert names == ["rail"] + ([f"fill{n}"] if n else []) + [f"label{n}"]
            palette = [l.colorID for l in layers[f"gauge{n}"]]
            if face == "Light Gauges":
                assert palette == ([0, 1, 0xFFFF] if n else [0, 0xFFFF])
            else:
                assert palette == ([0, 0xFFFF, 1] if n else [0, 1])
            if n:
                w = tt["glyf"]["fill" + str(n)].xMax
                assert abs(w - n * tt["glyf"]["rail"].xMax / 100) <= 1
    print(face, "OK")


for face in ("Values", "Gauges", "Light Gauges", "Actions"):
    check_names(face)

for face in ("Values", "Gauges", "Light Gauges"):
    check(face)

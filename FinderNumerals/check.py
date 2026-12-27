"""Verify every formatted percentage and samples of other numeric content."""

from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont

root = Path(__file__).resolve().parent


def check(face):
    path = root / ("QBTFinder" + face + ".ttf")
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
    if face == "Gauges":
        layers = tt["COLR"].ColorLayers
        assert sum(g.startswith("gauge") for g in layers) == 101
        for n in range(101):
            names = [layer.name for layer in layers["gauge" + str(n)]]
            assert names == ["rail"] + (["fill" + str(n)] if n else []) + [
                "label" + str(n)
            ]
            palette = [l.colorID for l in layers[f"gauge{n}"]]
            assert palette == ([0, 0xFFFF, 1] if n else [0, 1])
            if n:
                w = tt["glyf"]["fill" + str(n)].xMax
                assert abs(w - n * tt["glyf"]["rail"].xMax / 100) <= 1
    print(face, "OK")


for face in ("Values", "Gauges"):
    check(face)

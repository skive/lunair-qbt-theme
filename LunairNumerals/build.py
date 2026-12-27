"""Generate OpenType numeral faces for Qt on macOS, based on Inter (SIL OFL)."""

from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.fontBuilder import FontBuilder
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

root = Path(__file__).resolve().parent
src = TTFont(root / "Inter.ttf")
instantiateVariableFont(src, {"opsz": 14, "wght": 430}, inplace=True)
unit = src["head"].unitsPerEm
em = unit / 13
nums = "0123456789"
cset = {ord(c): src.getBestCmap()[ord(c)] for c in nums + "%,. -_[]()+"}


def names(word):
    return [cset[ord(c)] for c in word]


def build(bars, light=False):
    cmap = dict(cset)
    if bars:
        for code, glyph in src.getBestCmap().items():
            if 32 <= code <= 0x52F or 0x1E00 <= code <= 0x206F or code in (0x2212, 0x221E):
                cmap[code] = glyph
    order = list(dict.fromkeys([".notdef", *cmap.values()]))
    for g in order:
        for component in getattr(src["glyf"][g], "components", ()):
            if component.glyphName not in order:
                order.append(component.glyphName)
    version = "1.1" if bars else "1.0"

    family = "QBT Lunair " + ("Gauges" if bars else "Values")
    if light:
        family = "QBT Lunair Light Gauges"
    font = FontBuilder(unit, isTTF=True)
    glyphs = {g: src["glyf"][g] for g in order}
    metrics = {g: src["hmtx"][g] for g in order}
    colors = {}

    def add(n, p, width):
        g = p.glyph()
        g.recalcBounds(glyphs)
        metrics[n] = (width, getattr(g, "xMin", 0))
        glyphs[n] = g

    def pill(p, width, height=4):
        x = round(width * em)
        cy = round(4.25 * em)
        r = round(min(height, width) * em / 2)
        p.moveTo((r, cy + r))
        p.lineTo((x - r, cy + r))
        p.qCurveTo((x - r // 2, cy + r), (x, cy + r // 2), (x, cy))
        p.qCurveTo((x, cy - r // 2), (x - r // 2, cy - r), (x - r, cy - r))
        p.lineTo((r, cy - r))
        p.qCurveTo((r // 2, cy - r), (0, cy - r // 2), (0, cy))
        p.qCurveTo((0, cy + r // 2), (r // 2, cy + r), (r, cy + r))
        p.closePath()

    def compose(p, nn, advance):
        txt = names(str(nn) + "%")
        dx = advance - sum(metrics[g][0] for g in txt)
        for g in txt:
            p.addComponent(g, (1, 0, 0, 1, dx, 0))
            dx += metrics[g][0]

    fea = [
        "languagesystem DFLT dflt;",
        "languagesystem latn dflt;",
        "@digits = [" + " ".join(names(nums)) + "];",
        "@all = [" + " ".join(dict.fromkeys(cmap.values())) + "];",
        "lookup decimal { sub [comma period] @digits percent by percent; } decimal;",
        "lookup match {",
    ]
    # Only transform an isolated, complete percentage. Exclude punctuation,
    # numbers, times and filenames sharing a shaping run with the value.
    for count in (3, 2, 1):
        prefix = " ".join(["@digits'"] * count)
        suffix = "[comma period]' @digits' percent'"
        fea += [
            f"ignore sub @all {prefix} {suffix}, {prefix} {suffix} @all;",
            f"sub {prefix} [comma period]' lookup decimal @digits' percent';",
        ]
    fea.append("} match;")
    if bars:
        # Qt sets the foreground (0xFFFF) on selection. Dark uses that for
        # the fill, Light for the text. Their fixed CPAL colors are different.
        for g in dict.fromkeys(cmap.values()):
            if not light and glyphs[g].numberOfContours:
                colors[g] = [(g, 1)]
        rail = 48
        advance = round((rail + 42) * em)
        p = TTGlyphPen(glyphs)
        pill(p, rail)
        add("rail", p, advance)
        p = TTGlyphPen(glyphs)
        pill(p, rail, 0.65)
        add("guide", p, advance)
        fea.append("lookup bars {")
        for n in range(100, -1, -1):
            name = f"gauge{n}"
            text = f"label{n}"
            p = TTGlyphPen(glyphs)
            compose(p, n, advance)
            add(text, p, advance)
            layers = [("rail", 0)]
            if n > 0:
                p = TTGlyphPen(glyphs)
                pill(p, rail * n / 100)
                add(f"fill{n}", p, advance)
                layers.append((f"fill{n}", 1 if light else 0xFFFF))
            layers.append((text, 0xFFFF if light else 1))
            colors[name] = layers
            p = TTGlyphPen(glyphs)
            compose(p, n, advance)
            # Give even the empty gauge its full bounds in a monochrome renderer.
            p.addComponent("guide", (1, 0, 0, 1, 0, 0))
            if n:
                p.addComponent(f"fill{n}", (1, 0, 0, 1, 0, 0))
            add(name, p, advance)
            fea.append("sub " + " ".join(names(str(n) + "%")) + " by " + name + ";")
        fea.extend(["} bars;", "lookup gauge {"])
        for count in (3, 2, 1):
            prefix = " ".join(["@digits'"] * count)
            fea.extend(
                [
                    f"ignore sub @all {prefix} percent', {prefix} percent' @all;",
                    f"sub @digits' lookup bars "
                    + "@digits' " * (count - 1)
                    + "percent';",
                ]
            )
        fea.append("} gauge;")
    fea += [
        "feature rlig { lookup match; " + ("lookup gauge;" if bars else "") + " } rlig;"
    ]
    font.setupGlyphOrder(list(glyphs))
    font.setupCharacterMap(cmap)
    font.setupGlyf(glyphs)
    font.setupHorizontalMetrics(metrics)
    font.setupHorizontalHeader(ascent=1940, descent=-490, lineGap=0)
    font.setupOS2(
        sTypoAscender=1940,
        sTypoDescender=-490,
        usWinAscent=1940,
        usWinDescent=490,
        sTypoLineGap=0,
        usWeightClass=400,
    )
    font.setupNameTable(
        {
            "familyName": family,
            "styleName": "Regular",
            "uniqueFontIdentifier": family + " " + version,
            "fullName": family,
            "psName": family.replace(" ", "") + "-Regular",
            "version": "Version " + version,
            "copyright": (root / "OFL.txt").read_text().splitlines()[0],
            "licenseDescription": (root / "OFL.txt").read_text(),
            "licenseInfoURL": "https://openfontlicense.org/",
        }
    )
    font.font["head"].fontRevision = float(version)
    font.setupPost()
    font.setupMaxp()
    if colors:
        font.setupCOLR(colors)
        if light:
            font.setupCPAL([[(0.18, 0.23, 0.33, 0.19), (0.0, 0.40, 0.84, 1.0)]])
        else:
            font.setupCPAL([[(1.0, 1.0, 1.0, 0.21), (0.94, 0.94, 0.95, 1.0)]])
    addOpenTypeFeaturesFromString(font.font, "\n".join(fea))
    font.save(root / (family.replace(" ", "") + ".ttf"))


if __name__ == "__main__":
    build(True)
    build(False)
    build(True, light=True)

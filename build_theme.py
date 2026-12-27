"""Compile both Lunair themes, or just the variant named on the command line."""
import argparse
from pathlib import Path
import json
import os
import re
import shutil
import subprocess
import tempfile
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "dark"
LIGHT = ROOT / "light"
REQUIRED_ICONS = {
    "filter-all", "filter-active", "filter-inactive", "filter-stalled",
    "trackers", "trackerless", "tracker-error", "tracker-warning",
    "tags", "view-categories", "torrent-start",
    "downloading", "upload", "stalledDL", "stalledUP", "stopped",
    "checked-completed", "queued", "force-recheck", "set-location", "error",
}


def light_sources(dest):
    """Reuse the geometry in dark/ while giving Light its own palette and states."""
    palette = json.loads((LIGHT / "palette.json").read_text(encoding="utf-8"))
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "icons").mkdir(exist_ok=True)
    shutil.copyfile(LIGHT / "config.json", dest / "config.json")

    def tint(path, colors):
        def replace(match):
            key = match.group().lower()
            if key not in colors:
                raise ValueError(f"No light color for {key} in {path.name}")
            return colors[key]

        return re.sub(r"#[a-fA-F0-9]{3,8}\b", replace, path.read_text(encoding="utf-8"))

    sheet = tint(SRC / "stylesheet.qss", palette["stylesheet"])
    # Do not keep a dependency on the dark COLR font in the light package.
    sheet = sheet.replace("QBT Lunair Gauges", "QBT Lunair Light Gauges")
    # Light selection retains the per-torrent highlight on a pale background.
    # Dark uses white to keep a selected bar visible on saturated blue.
    sheet = re.sub(r'^QProgressBar\[visible="false"\]\[value="-1"\]::chunk:selected .*$', "", sheet, flags=re.M)
    sheet += "\n" + (LIGHT / "overrides.qss").read_text(encoding="utf-8")
    (dest / "stylesheet.qss").write_text(sheet, encoding="utf-8")
    for folder in (SRC, SRC / "icons"):
        for path in folder.glob("*.svg"):
            if path.is_symlink():
                raise ValueError(f"Unexpected symlink {path}")
            svg = tint(path, palette["svg"])
            if path.stem.startswith(("bar-", "hover", "down")):
                svg = svg.replace('fill-opacity=".155"', 'fill-opacity=".075"')
                svg = svg.replace('fill-opacity=".24"', 'fill-opacity=".14"')
            (dest / path.relative_to(SRC)).write_text(svg, encoding="utf-8")
    arrow = tint(SRC / "next.svg", {"#dedede": "#ffffff"})
    (dest / "next-selected.svg").write_text(arrow, encoding="utf-8")


def resources(source):
    """Only package theme assets. All paths are relative to the Qt mount point."""
    files = {"config.json", "stylesheet.qss"}
    for path in (source, source / "icons"):
        for asset in path.glob("*.svg"):
            if asset.is_symlink():
                raise ValueError(f"Unexpected symlink {asset}")
            ET.parse(asset)
            files.add(asset.relative_to(source).as_posix())
    config = json.loads((source / "config.json").read_text(encoding="utf-8"))
    if not config.get("colors"):
        raise ValueError("Missing theme palette")
    sheet = (source / "stylesheet.qss").read_text(encoding="utf-8")
    required = {f"icons/{key}.svg" for key in REQUIRED_ICONS}
    required.update(re.findall(r":/uitheme/([^\s\)\x22\x27]+)", sheet))
    if missing := required - files:
        raise ValueError(f"Missing theme assets {sorted(missing)}")
    qrc = ET.Element("RCC")
    group = ET.SubElement(qrc, "qresource", prefix="/")
    for name in sorted(files):
        ET.SubElement(group, "file", alias=name).text = (source / name).as_posix()
    return ET.ElementTree(qrc)


def build(variant):
    compiler = os.environ.get("RCC") or shutil.which("rcc") or shutil.which("pyside6-rcc")
    if not compiler:
        raise SystemExit("Set RCC to the Qt 6 rcc executable or install PySide6-Essentials.")
    with tempfile.TemporaryDirectory(dir=ROOT) as temp:
        destination = ROOT / f"Lunair-{variant.title()}.qbtheme"
        source = SRC
        if variant == "light":
            source = Path(temp) / "light"
            light_sources(source)
        qrc = Path(temp) / destination.with_suffix(".qrc").name
        out = Path(temp) / destination.name
        resources(source).write(qrc, encoding="utf-8")
        subprocess.run([compiler, "--binary", "--no-compress", "-o", out, qrc], check=True)
        if out.read_bytes()[:4] != b"qres":
            raise ValueError("Invalid binary Qt resource")
        out.replace(destination)
    print(f"{destination.name} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("variant", choices=("dark", "light", "both"), nargs="?", default="both")
    args = parser.parse_args()
    for variant in (("dark", "light") if args.variant == "both" else (args.variant,)):
        build(variant)

"""Build Lunair Dark with Qt's resource compiler."""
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
DEST = ROOT / "Lunair-Dark.qbtheme"
REQUIRED_ICONS = {
    "filter-all", "filter-active", "filter-inactive", "filter-stalled",
    "trackers", "trackerless", "tracker-error", "tracker-warning",
    "tags", "view-categories", "torrent-start",
    "downloading", "upload", "stalledDL", "stalledUP", "stopped",
    "checked-completed", "queued", "force-recheck", "set-location", "error",
}


def resources():
    """Only package theme assets. All paths are relative to the Qt mount point."""
    files = {"config.json", "stylesheet.qss"}
    for path in (SRC, SRC / "icons"):
        for asset in path.glob("*.svg"):
            if asset.is_symlink():
                raise ValueError(f"Unexpected symlink {asset}")
            ET.parse(asset)
            files.add(asset.relative_to(SRC).as_posix())
    config = json.loads((SRC / "config.json").read_text(encoding="utf-8"))
    if not config.get("colors"):
        raise ValueError("Missing theme palette")
    sheet = (SRC / "stylesheet.qss").read_text(encoding="utf-8")
    required = {f"icons/{key}.svg" for key in REQUIRED_ICONS}
    required.update(re.findall(r":/uitheme/([^\s\)\x22\x27]+)", sheet))
    if missing := required - files:
        raise ValueError(f"Missing theme assets {sorted(missing)}")
    qrc = ET.Element("RCC")
    group = ET.SubElement(qrc, "qresource", prefix="/")
    for name in sorted(files):
        ET.SubElement(group, "file", alias=name).text = (SRC / name).as_posix()
    return ET.ElementTree(qrc)


def build():
    compiler = os.environ.get("RCC") or shutil.which("rcc") or shutil.which("pyside6-rcc")
    if not compiler:
        raise SystemExit("Set RCC to the Qt 6 rcc executable or install PySide6-Essentials.")
    with tempfile.TemporaryDirectory(dir=ROOT) as temp:
        qrc = Path(temp) / "Lunair-Dark.qrc"
        out = Path(temp) / DEST.name
        resources().write(qrc, encoding="utf-8")
        subprocess.run([compiler, "--binary", "--no-compress", "-o", out, qrc], check=True)
        if out.read_bytes()[:4] != b"qres":
            raise ValueError("Invalid binary Qt resource")
        out.replace(DEST)
    print(f"{DEST.name} ({DEST.stat().st_size} bytes)")


if __name__ == "__main__":
    build()

"""Paint packaged resources the same way qBittorrent's ProgressBarPainter does."""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PySide6.QtCore import QFile, QRect, QResource, QSize, Qt
from PySide6.QtGui import (
    QColor,
    QFontDatabase,
    QFontInfo,
    QIcon,
    QImage,
    QPalette,
    QStandardItem,
    QStandardItemModel,
)
from PySide6.QtWidgets import (
    QApplication,
    QProgressBar,
    QProxyStyle,
    QStyle,
    QStyledItemDelegate,
    QStyleOptionProgressBar,
    QStyleOptionViewItem,
    QTreeView,
)

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("variant", choices=("Light", "Dark"))
parser.add_argument(
    "--system-fonts",
    action="store_true",
    help="Simulate a Mac with no Lunair fonts installed.",
)
args = parser.parse_args()
variant = args.variant
app = QApplication([])
assert QResource.registerResource(str(ROOT / f"Lunair-{variant}.qbtheme"), "/uitheme")


def read(name):
    f = QFile(":/uitheme/" + name)
    assert f.open(QFile.ReadOnly)
    return bytes(f.readAll()).decode()


colors = json.loads(read("config.json"))["colors"]
app.styleHints().setColorScheme(getattr(Qt.ColorScheme, variant))
sheet = read("stylesheet.qss")
if args.system_fonts:
    # Skip registration and mask the first-choice families even on a Mac
    # that has them installed. Preserve the actual packaged fallback list.
    sheet = sheet.replace('"QBT Lunair ', '"UnavailableForTest ')
else:
    for font in (ROOT / "LunairNumerals").glob("QBT*.ttf"):
        font_id = QFontDatabase.addApplicationFontFromData(font.read_bytes())
        assert font_id >= 0, font.name
app.setStyleSheet(sheet)


class TransferListWidget(QTreeView):
    pass


class TorrentContentWidget(QTreeView):
    pass


class PeerListWidget(QTreeView):
    pass


def check_fonts(view, bar):
    files = TorrentContentWidget()
    files.setObjectName("filesList")
    peers = PeerListWidget()
    gauges = "Light Gauges" if variant == "Light" else "Gauges"
    for widget, face in (
        (view, "Values"),
        (files, "Values"),
        (bar, "Values"),
        (peers, gauges),
    ):
        widget.ensurePolished()
        family = QFontInfo(widget.font()).family()
        if args.system_fonts:
            assert ".AppleSystemUIFont" in widget.font().families()
            assert "Lunair" not in family and "UnavailableForTest" not in family
        else:
            assert family == "QBT Lunair " + face, family

    # The peer column is plain model text, with or without a glyph substitution.
    metrics = peers.fontMetrics()
    assert max(metrics.horizontalAdvance(t) for t in ("100.0%", "99,9%")) <= 92
    if args.system_fonts:
        assert metrics.horizontalAdvance("99,9%") > metrics.horizontalAdvance("99%")
        # A saturated blue brush intended for the gauge would tint every cell.
        assert peers.palette().color(QPalette.Text).saturation() < 65

    opt = QStyleOptionProgressBar()
    opt.initFrom(bar)
    opt.rect = QRect(0, 1, 100, 32)
    opt.state |= QStyle.State_Horizontal
    opt.textVisible = True
    for text in ("0%", "9.5%", "88,8%", "99.9%", "100%", "100,0%"):
        opt.text = text
        track = bar.style().subElementRect(QStyle.SE_ProgressBarGroove, opt, bar)
        label = bar.style().subElementRect(QStyle.SE_ProgressBarLabel, opt, bar)
        assert track.height() == 4 and track.width() >= 40
        assert label.left() - track.right() - 1 >= 6, (opt.text, track, label)
        assert label.right() == opt.rect.right()


class Delegate(QStyledItemDelegate):
    def __init__(self, parent):
        super().__init__(parent)
        self.bar = QProgressBar()
        self.style = QProxyStyle("fusion")
        self.style.setParent(self.bar)
        self.bar.setStyle(self.style)

    def paint(self, p, option, index):
        if index.column() != 1:
            return super().paint(p, option, index)
        opt = QStyleOptionViewItem(option)
        if index.row() == 3:
            opt.state &= ~QStyle.State_Enabled
        b = QStyleOptionProgressBar()
        b.initFrom(self.bar)
        b.maximum, b.minimum = 100, 0
        b.progress, b.text, b.textVisible = index.data(Qt.UserRole), index.data(), True
        b.rect = opt.rect.adjusted(0, 1, 0, -1)
        b.state = opt.state | QStyle.State_Horizontal
        b.palette.setCurrentColorGroup(
            QPalette.Active if opt.state & QStyle.State_Enabled else QPalette.Disabled
        )
        b.palette.setColor(QPalette.Highlight, index.data(Qt.ForegroundRole).color())
        style = self.bar.style()
        p.save()
        style.drawPrimitive(QStyle.PE_PanelItemViewItem, opt, p, opt.widget)
        style.drawControl(QStyle.CE_ProgressBar, b, p, self.bar)
        p.restore()


tree = TransferListWidget()
tree.setAttribute(Qt.WA_DontShowOnScreen)
tree.setAlternatingRowColors(True)
tree.setUniformRowHeights(True)
tree.setRootIsDecorated(False)
tree.setAllColumnsShowFocus(True)
tree.setIconSize(QSize(16, 16))
tree.setItemDelegate(Delegate(tree))
check_fonts(tree, tree.itemDelegate().bar)
model = QStandardItemModel(tree)
model.setHorizontalHeaderLabels(["Имя", "Прогресс", "Состояние"])
for key, icon, name, progress, status in [
    ("Downloading", "downloading", "Pacific Coast · RAW", 64, "Загружается"),
    ("Uploading", "upload", "Forest Sessions · FLAC", 100, "Раздаётся"),
    ("StoppedUploading", "checked-completed", "Night Sky · TIFF", 100, "Завершён"),
    ("StoppedDownloading", "stopped", "Live at the Bay · WAV", 36, "Остановлено"),
    ("StalledUploading", "stalledUP", "Open Maps · 2026", 100, "Ожидание отдачи"),
    ("StalledDownloading", "stalledDL", "Debian · arm64.iso", 47, "Ожидание загрузки"),
    ("ForcedDownloading", "downloading", "Field recordings · WAV", 33, "Загружается"),
]:
    tint = colors["TransferList." + key]
    assert tint in read(f"icons/{icon}.svg")
    label = "100%" if progress == 100 else f"{progress},7%"
    cells = [QStandardItem(v) for v in [name, label, status]]
    cells[0].setIcon(QIcon(f":/uitheme/icons/{icon}.svg"))
    cells[1].setData(progress, Qt.UserRole)
    for cell in cells:
        cell.setForeground(QColor(tint))
    model.appendRow(cells)
tree.setModel(model)
tree.setColumnWidth(0, 218)
tree.setColumnWidth(1, 151)
tree.setCurrentIndex(model.index(6, 0))
tree.resize(552, 279)
tree.show()
app.processEvents()
tree.resize(552, tree.header().height() + tree.sizeHintForRow(0) * 7)
app.processEvents()
im = QImage(tree.size() * 2, QImage.Format_ARGB32_Premultiplied)
im.setDevicePixelRatio(2)
im.fill(QColor(colors["Palette.Base"]))
tree.render(im)
target = ROOT / "build" / "checks"
target.mkdir(exist_ok=True, parents=True)
suffix = "-system" if args.system_fonts else ""
assert im.save(str(target / f"{variant}{suffix}.png"))
for row in range(7):
    point = tree.viewport().mapTo(tree, tree.visualRect(model.index(row, 1)).topLeft())
    fill = im.pixelColor((point.x() + 16) * 2, (point.y() + 17) * 2)
    # The outer edge must show the track, never Fusion's dark pen.
    if row in (0, 1, 2, 4, 5):
        edge = im.pixelColor((point.x() + 16) * 2, (point.y() + 15) * 2)
        track = QColor("#d7dae0" if variant == "Light" else "#515154")
        assert edge == track, (row, edge.name(), track.name())
    if row in (0, 5):
        assert fill.blue() > fill.green() > fill.red()
    if row in (1, 2, 4):
        assert fill.green() > fill.red() and fill.green() > fill.blue()
    if row == 3:
        assert max(fill.getRgb()[:3]) - min(fill.getRgb()[:3]) < 12

# A selected seeding torrent must not inherit the download accent.
tree.setCurrentIndex(model.index(1, 0))
app.processEvents()
tree.render(im)
point = tree.viewport().mapTo(tree, tree.visualRect(model.index(1, 1)).topLeft())
selected = im.pixelColor((point.x() + 16) * 2, (point.y() + 17) * 2)
if variant == "Light":
    assert selected.green() > max(selected.red(), selected.blue()), selected.name()
else:
    assert min(selected.getRgb()[:3]) > 245, selected.name()
print("Selected seeding", selected.name())

# At 0% even the first few pixels must be free of fill and end markers.
model.item(3, 1).setData(0, Qt.UserRole)
model.item(3, 1).setText("0%")
tree.render(im)
point = tree.viewport().mapTo(tree, tree.visualRect(model.index(3, 1)).topLeft())
for dx in range(7, 45):
    assert im.pixelColor(2 * (point.x() + dx), 2 * (point.y() + 17)) == track
print(variant, "system" if args.system_fonts else "Lunair", "OK")

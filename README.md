# Lunair Dark

A Finder-inspired dark theme for the **qBittorrent desktop app on macOS**. Tested with qBittorrent 5.2.3 and the Russian interface.

[Русская инструкция](README.ru.md) · [Theme file](Lunair-Dark.qbtheme) · [Companion fonts](FinderNumerals/)

![Lunair Dark showing the sidebar, transfer list, progress bars and file tree](docs/preview.png)

*Preview rendered with Qt using sample data.*

Lunair groups toolbar buttons, gives the transfer list and details pane separate rounded frames, and keeps the selected row visible across columns. The sidebar uses folder, tag and globe icons. Thin progress bars turn white on a selected row.

## Install on macOS

1. Choose **Code → Download ZIP** on GitHub and unzip the archive. Keep `Lunair-Dark.qbtheme` in a permanent location. qBittorrent loads it at startup.
2. In **Font Book**, install the three files starting with `QBTFinder` from [FinderNumerals](FinderNumerals/). Skip any you already have. The source font `Inter.ttf` is only used for development.
3. In qBittorrent, open **Settings → Behavior**, enable **Use custom UI Theme**, select `Lunair-Dark.qbtheme`, then quit and reopen the app.

To switch back, turn off the custom theme and restart qBittorrent. The three QBT fonts can then be removed in Font Book.

## Compatibility

- **QBT Finder Values** displays whole percentages. **QBT Finder Gauges** draws progress bars in the Peers tab. The underlying values and sorting stay unchanged.
- **QBT Finder Actions** adds icons to Russian menu labels. Other languages and future translations may show plain text. A category named like a command can pick up the command icon.
- Widget spacing and column sizes target the default macOS text size. Other Qt versions and display settings can change the layout. The Web UI is separate.

## Build from source

The editable theme lives in [dark/](dark/). With Python and the Qt 6 resource compiler on your PATH, run `python3 build_theme.py` from the repository root. Set `RCC` to an explicit compiler path if needed.

For a complete build including the three fonts, use Python 3.14 and the pinned dependencies.

```sh
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-build.txt
python build_theme.py
python FinderNumerals/build.py
python FinderNumerals/actions.py
python FinderNumerals/check.py
```

The theme compiler checks SVG syntax and resource references before replacing `Lunair-Dark.qbtheme`. The font tests cover percentages from 0 to 100 in steps of 0.1 with both decimal separators.

## Fonts

[Inter](https://github.com/rsms/inter) and the derived QBT Finder fonts are distributed under the [SIL Open Font License 1.1](FinderNumerals/OFL.txt). The three custom font families have their own names so they can coexist with system fonts.

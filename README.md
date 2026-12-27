# Lunair

Light and dark themes for **qBittorrent on macOS** · [Русская инструкция](README.ru.md)

**[Download Light ↓](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Light.qbtheme)** · **[Download Dark ↓](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Dark.qbtheme)** · [Both themes in a ZIP](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Light-and-Dark-macOS.zip)

**Lunair 1.2.0** needs just one `.qbtheme` file. With the macOS system font, you get decimal percentages and slim progress bars in the transfer list and Content tab. The Peers tab shows progress as a percentage.

## Install on macOS

1. Save `Lunair-Light.qbtheme` or `Lunair-Dark.qbtheme` in a permanent folder. If you downloaded a ZIP, unzip it first.
2. In qBittorrent, open **Settings → Behavior**. Set **Color scheme** to **Light** or **Dark** to match the file. Enable **Use custom UI Theme** and select the `.qbtheme` file.
3. For color-coded progress bars, enable **Use different text colors by torrent states** and **Make progress bars follow text colors**. Quit and reopen qBittorrent.

**Upgrading from 1.1.x?** Replace the theme file in place and restart qBittorrent. Any Lunair fonts you already have will keep working.

Blue means downloading, green means seeding or completed, and gray means a stopped download. An up arrow marks seeding torrents and a checkmark marks completed ones. If all the bars are blue, check both options in step 3. The blue piece map on the General tab is separate.

## Optional fonts

[Fonts only](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Optional-Fonts.zip) · [Light with fonts](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Light-macOS.zip) · [Dark with fonts](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Dark-macOS.zip)

Theme ZIPs include an `Optional Fonts` folder. Install just the files you want in **Font Book**. Restart qBittorrent after installing or disabling any of them. The same theme file works either way.

| Feature | File |
| --- | --- |
| Whole percentages in Transfers, Content and General | `QBTLunairValues.ttf` |
| Peer bars with whole percentages in Light | `QBTLunairLightGauges.ttf` |
| Peer bars with whole percentages in Dark | `QBTLunairGauges.ttf` |
| Icons next to supported Russian context menu commands | `QBTLunairActions.ttf` |

For example, install only **Values** to display `64.7%` as `64%` in the transfer list. The underlying values and sort order stay the same. All menu commands work without **Actions**.

<details>
<summary>Compare the system font (left) with optional fonts (right) in the Russian interface</summary>

![Lunair Light with and without optional percentages, peer bars and menu icons](docs/light-fonts.png)

![Lunair Dark with and without optional percentages, peer bars and menu icons](docs/dark-fonts.png)

</details>

## Lunair Light

White panels, a soft gray sidebar and a light blue selection. This preview uses the macOS system font.

![Lunair Light in English with an icon-only toolbar and the Content tab](docs/light-en-icons.png)

<details>
<summary>Peers with toolbar labels, Search and Russian previews</summary>

**System font**

![Lunair Light with numeric progress in Peers](docs/light-en-labels.png)

**Optional fonts**

![Lunair Light with progress bars in Peers](docs/light-en-optional.png)

![Search in Lunair Light](docs/light-en-search.png)

![Lunair Light in Russian with icons only](docs/light-ru-icons.png)

![Lunair Light in Russian with labels and the system font](docs/light-ru-labels.png)

![Lunair Light in Russian with optional fonts](docs/light-ru-optional.png)

![Search in Russian in Lunair Light](docs/light-ru-search.png)

</details>

## Lunair Dark

Graphite panels and a dark sidebar frame the transfer list. Thin progress bars turn white in the selected row. This preview uses the macOS system font.

![Lunair Dark in English with an icon-only toolbar and the Content tab](docs/en-icons.png)

<details>
<summary>Peers with toolbar labels, Search and Russian previews</summary>

**System font**

![Lunair Dark with numeric progress in Peers](docs/en-labels.png)

**Optional fonts**

![Lunair Dark with progress bars in Peers](docs/dark-en-optional.png)

![Search in Lunair Dark](docs/dark-en-search.png)

![Lunair Dark in Russian with icons only](docs/preview.png)

![Lunair Dark in Russian with labels and the system font](docs/ru-labels.png)

![Lunair Dark in Russian with optional fonts](docs/dark-ru-optional.png)

![Search in Russian in Lunair Dark](docs/dark-ru-search.png)

</details>

*All previews use sample data rendered in Qt. Click an image for full resolution.*

## Compatibility

- Tested with qBittorrent 5.2.3 for macOS at the default text size. Other Qt versions and display settings can affect spacing. The Web UI is separate.
- **Actions** depends on Russian command names. Translations may change, and a category named like a command can pick up its icon.
- To show Search, choose **View → Search Engine**. To restore the original appearance, disable the custom theme, select **System** for the color scheme and restart the app.

## Build from source

The themes share a layout and SVG shapes in [dark/](dark/). The [light/](light/) folder contains the light configuration, color map and style overrides. The builder applies them in a temporary directory, leaving the base files intact.

Run `python3 build_theme.py` to compile both files, or pass `light` or `dark` to build one. The builder looks for Qt 6's `rcc` or `pyside6-rcc` on your PATH. Set `RCC` to an explicit compiler path if needed.

For a complete build including the four fonts, use Python 3.14 and the pinned dependencies.

```sh
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-build.txt
python build_theme.py
python LunairNumerals/build.py
python LunairNumerals/actions.py
python LunairNumerals/check.py
python check_progress.py Light --system-fonts
python check_progress.py Dark --system-fonts
python check_progress.py Light
python check_progress.py Dark
```

The `--system-fonts` flag masks the optional family names in memory to exercise the packaged fallback even on a Mac with Lunair fonts installed. Without it, Qt loads the bundled fonts for that test process only. The checks cover label spacing, bar colors, row selection and the absence of a dark outline. They save sample images to `build/checks/`.

The theme compiler checks SVG syntax and resource references before replacing each theme file. The tests check the family names and stylesheet references for all four fonts. The numeric tests cover percentages from 0 to 100 in steps of 0.1 with both decimal separators.

## Fonts

[Inter](https://github.com/rsms/inter) and the derived QBT Lunair fonts are distributed under the [SIL Open Font License 1.1](LunairNumerals/OFL.txt). The four custom font families have their own names so they can coexist with system fonts.

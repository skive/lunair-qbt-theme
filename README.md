# Lunair

Light and dark themes for the **qBittorrent desktop app on macOS**. Both tested with qBittorrent 5.2.3.

[Русская инструкция](README.ru.md) · **[Download both for macOS ↓](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Light-and-Dark-macOS.zip)** · [Light ↓](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Light-macOS.zip) · [Dark ↓](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Dark-macOS.zip)

**Lunair 1.1.1** highlights the active tab below the transfer list in bright blue in both themes. Short, faint lines in the header show where to drag to resize columns.

Transfer icons and slim progress bars show the torrent state. Blue means downloading, green means seeding or completed, and gray means a stopped download. An up arrow marks seeding torrents and a checkmark marks completed ones.

Upgrading from 1.1.0? Replace the `.qbtheme` files and restart qBittorrent. The fonts and settings are unchanged.

Upgrading from 1.0? Replace the `.qbtheme` files, enable both settings in [step 4](#install-on-macos) and restart qBittorrent. Keep your existing fonts.

## Lunair Light

White panels, a soft gray sidebar and a light blue selection keep filenames, status icons and percentages easy to read.

![Lunair Light in English with an icon-only toolbar and the Content tab](docs/light-en-icons.png)

<details>
<summary>Text beside icons, Search and Russian previews</summary>

![Lunair Light in English with labels and the Peers tab](docs/light-en-labels.png)

![Search with sample results in Lunair Light](docs/light-en-search.png)

![Lunair Light in Russian with icons only](docs/light-ru-icons.png)

![Lunair Light in Russian with labels and the Peers tab](docs/light-ru-labels.png)

![Search in Russian in Lunair Light](docs/light-ru-search.png)

</details>

## Lunair Dark

Graphite panels and a dark sidebar frame the transfer list. Thin progress bars turn white in the selected row.

![Lunair Dark in English with an icon-only toolbar and the Content tab](docs/en-icons.png)

<details>
<summary>Text beside icons, Search and Russian previews</summary>

![Lunair Dark in English with labels and the Peers tab](docs/en-labels.png)

![Search with sample results in Lunair Dark](docs/dark-en-search.png)

![Lunair Dark in Russian with icons only](docs/preview.png)

![Lunair Dark in Russian with labels and the Peers tab](docs/ru-labels.png)

![Search in Russian in Lunair Dark](docs/dark-ru-search.png)

</details>

*All previews use sample data rendered in Qt. Click an image for full resolution.*

## Install on macOS

1. Unzip your download. Keep the `.qbtheme` files in a permanent folder. qBittorrent reads the active file at startup.
2. Open the `LunairNumerals` folder and install the `QBTLunair*.ttf` files in **Font Book**. Each single-theme ZIP contains three fonts. The combined ZIP contains four. If you already have Lunair Dark, add only `QBTLunairLightGauges.ttf` for Light.
3. In qBittorrent, open **Settings → Behavior**. Set **Color scheme** as shown below, enable **Use custom UI Theme** and choose the matching file.
4. Under **Behavior**, enable **Use different text colors by torrent states** and **Make progress bars follow text colors**. Quit and reopen qBittorrent.

Status colors apply to the transfer list. The General tab has a separate blue map of downloaded pieces. If every transfer bar is blue, check both options in step 4.

| Color scheme | Theme | Peer progress font |
| --- | --- | --- |
| Light | [Lunair-Light.qbtheme](Lunair-Light.qbtheme) | QBTLunairLightGauges.ttf |
| Dark | [Lunair-Dark.qbtheme](Lunair-Dark.qbtheme) | QBTLunairGauges.ttf |

Both themes use `QBTLunairValues.ttf` and `QBTLunairActions.ttf`. To switch themes, repeat step 3 and restart the app. To restore the original appearance, disable the custom theme, select **System** for the color scheme and restart the app.

To show the Search tab, choose **View → Search Engine**.

## Compatibility

- **QBT Lunair Values** displays whole percentages. The two **Gauges** fonts draw progress bars in the Peers tab. The underlying values and sorting stay unchanged.
- **QBT Lunair Actions** adds icons to Russian menu labels. Other languages and future translations may show plain text. A category named like a command can pick up the command icon.
- Widget spacing and column sizes target the default macOS text size. Other Qt versions and display settings can change the layout. The Web UI is separate.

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
python check_progress.py Light
python check_progress.py Dark
```

The progress checks render both themes in Qt and check the bar colors, row selection and absence of a dark outline. They save sample images to `build/checks/`.

The theme compiler checks SVG syntax and resource references before replacing each theme file. The tests check the family names and stylesheet references for all four fonts. The numeric tests cover percentages from 0 to 100 in steps of 0.1 with both decimal separators.

## Fonts

[Inter](https://github.com/rsms/inter) and the derived QBT Lunair fonts are distributed under the [SIL Open Font License 1.1](LunairNumerals/OFL.txt). The four custom font families have their own names so they can coexist with system fonts.

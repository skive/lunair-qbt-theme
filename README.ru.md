# Lunair

Светлая и тёмная темы для **qBittorrent на macOS** · [English](README.md)

**[Скачать Light ↓](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Light.qbtheme)** · **[Скачать Dark ↓](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Dark.qbtheme)** · [Обе темы в ZIP](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Light-and-Dark-macOS.zip)

В **Lunair 1.2.0** для установки достаточно одного файла `.qbtheme`. С системным шрифтом macOS видны десятые доли процента. Тонкие полоски прогресса в списке торрентов и на вкладке «Файлы» остаются. В «Пирах» прогресс выводится числом.

## Установка на macOS

1. Сохраните `Lunair-Light.qbtheme` или `Lunair-Dark.qbtheme` в постоянной папке. Если скачали ZIP, сначала распакуйте его.
2. В qBittorrent откройте **«Настройки» → «Поведение»**. Выберите светлую цветовую схему для Light или тёмную для Dark. Включите пользовательскую тему и укажите файл `.qbtheme`.
3. Для цветных полосок в списке включите **«Использовать разные цвета текста на основе состояний торрента»** и **«Использовать цвета текста для индикаторов прогресса»**. Полностью закройте qBittorrent и откройте снова.

**Обновление с версии 1.1.x** — замените файл темы по прежнему пути и перезапустите qBittorrent. Установленные шрифты Lunair продолжат работать.

Синий цвет означает загрузку, зелёный — раздачу или завершение, серый — остановленную загрузку. Стрелка вверх обозначает раздачу, галочка — завершённый торрент. Если все полоски синие, проверьте обе галочки из шага 3. Синяя карта частей на вкладке «Главное» работает отдельно.

## Дополнительные шрифты

[Скачать шрифты отдельно](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Optional-Fonts.zip) · [Light со шрифтами](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Light-macOS.zip) · [Dark со шрифтами](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Dark-macOS.zip)

В архивах с темами шрифты лежат в папке `Optional Fonts`. Каждый можно установить отдельно через приложение **«Шрифты»**. После установки или отключения шрифта перезапустите qBittorrent. Файл темы остаётся тем же.

| Что добавить | Файл |
| --- | --- |
| Целые проценты в списке торрентов, «Файлах» и «Главном» | `QBTLunairValues.ttf` |
| Полоски и целые проценты в «Пирах» для Light | `QBTLunairLightGauges.ttf` |
| Полоски и целые проценты в «Пирах» для Dark | `QBTLunairGauges.ttf` |
| Значки рядом с русскими командами контекстных меню | `QBTLunairActions.ttf` |

Например, для целых процентов в основном списке достаточно **Values**. Он показывает `64,7%` как `64%`, без округления вверх. Значения и порядок сортировки сохраняются. Меню работает со всеми командами и без **Actions**.

![Сравнение процентов, пиров и команд меню в Lunair Dark без шрифтов и с ними](docs/dark-fonts.png)

<details>
<summary>Такое же сравнение в Lunair Light</summary>

![Проценты, пиры и команды меню в Lunair Light без шрифтов и с ними](docs/light-fonts.png)

</details>

## Lunair Light

Светлые панели, серый сайдбар и голубое выделение строки. На основном снимке используется системный шрифт macOS.

![Lunair Light на русском с панелью значков и вкладкой «Файлы»](docs/light-ru-icons.png)

<details>
<summary>«Пиры» с подписями на панели, «Поисковик» и английский интерфейс</summary>

**Системный шрифт**

![Lunair Light с текстовыми процентами в «Пирах»](docs/light-ru-labels.png)

**С дополнительными шрифтами**

![Lunair Light со шкалами в «Пирах»](docs/light-ru-optional.png)

![Поиск на русском в Lunair Light](docs/light-ru-search.png)

![Lunair Light на английском с панелью значков](docs/light-en-icons.png)

![Lunair Light на английском с подписями и системным шрифтом](docs/light-en-labels.png)

![Lunair Light на английском с дополнительными шрифтами](docs/light-en-optional.png)

![Поиск на английском в Lunair Light](docs/light-en-search.png)

</details>

## Lunair Dark

Графитовые панели и тёмный сайдбар. В выделенной строке полоска прогресса становится белой. На основном снимке используется системный шрифт macOS.

![Lunair Dark на русском с панелью значков и вкладкой «Файлы»](docs/preview.png)

<details>
<summary>«Пиры» с подписями на панели, «Поисковик» и английский интерфейс</summary>

**Системный шрифт**

![Lunair Dark с текстовыми процентами в «Пирах»](docs/ru-labels.png)

**С дополнительными шрифтами**

![Lunair Dark со шкалами в «Пирах»](docs/dark-ru-optional.png)

![Поиск на русском в Lunair Dark](docs/dark-ru-search.png)

![Lunair Dark на английском с панелью значков](docs/en-icons.png)

![Lunair Dark на английском с подписями и системным шрифтом](docs/en-labels.png)

![Lunair Dark на английском с дополнительными шрифтами](docs/dark-en-optional.png)

![Поиск на английском в Lunair Dark](docs/dark-en-search.png)

</details>

*Примеры отрисованы в Qt на тестовых данных. Нажмите на изображение, чтобы открыть его в полном размере.*

## Совместимость

- Темы проверены с настольным qBittorrent 5.2.3 на macOS при стандартном размере текста. Версия Qt и масштаб интерфейса могут влиять на отступы. У веб-интерфейса своё оформление.
- Значки **Actions** зависят от русского перевода. Категория с названием команды тоже может получить её значок. [Как работают значки](LunairNumerals/ACTIONS.md) · [Как работают проценты](LunairNumerals/README.md)
- Открыть поиск можно через **«Вид» → «Поисковик»**. Для возврата к стандартному оформлению отключите пользовательскую тему, выберите системную цветовую схему и перезапустите qBittorrent.

## Сборка

В папке [dark/](dark/) находятся общая разметка и исходные SVG. В [light/](light/) лежат настройки светлой темы, таблица замены цветов и дополнительные стили. Сборщик применяет их во временной папке и сохраняет исходные файлы без изменений.

Выполните `python3 build_theme.py` из корня проекта для сборки обеих тем. Для сборки одной темы добавьте аргумент `light` или `dark`. Сборщик ищет компилятор ресурсов Qt 6 в PATH. Путь к исполняемому файлу можно указать в переменной `RCC`.

Для сборки тем вместе со шрифтами используйте Python 3.14.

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

С ключом `--system-fonts` тест подменяет имена дополнительных шрифтов в памяти, чтобы проверить системный вариант даже на Mac с установленными шрифтами Lunair. Без ключа Qt загружает шрифты только в тестовый процесс. Проверки охватывают ширину подписей, цвета шкал, выделение строки и отсутствие тёмной рамки. Примеры сохраняются в `build/checks/`.

Сборщик проверяет SVG и ссылки на ресурсы перед заменой каждого файла темы. Тесты проверяют имена всех четырёх шрифтов и ссылки на них в стилях. Проверки числовых шрифтов охватывают значения от 0 до 100 с шагом в одну десятую для разделителей «,» и «.».

[Inter](https://github.com/rsms/inter) и производные шрифты QBT Lunair распространяются по лицензии [SIL Open Font License 1.1](LunairNumerals/OFL.txt).

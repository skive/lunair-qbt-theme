# Lunair

Светлая и тёмная темы для **qBittorrent на macOS**. Обе проверены в qBittorrent 5.2.3.

[English](README.md) · **[Обе темы для macOS ↓](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Light-and-Dark-macOS.zip)** · [Light ↓](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Light-macOS.zip) · [Dark ↓](https://github.com/skive/lunair-qbt-theme/releases/latest/download/Lunair-Dark-macOS.zip)

Каждый ZIP содержит файлы темы, шрифты и инструкцию на русском и английском языках.

В обеих темах список раздач и панель сведений разделены. Тонкие полоски прогресса показывают целые проценты. В поиске можно открыть несколько вкладок и отфильтровать результаты по имени, размеру и числу сидов.

## Lunair Light

Белые панели, светло-серое боковое меню и голубое выделение. На выбранной строке хорошо видны цветные значки состояний, названия и проценты.

![Lunair Light со значками и вкладкой «Файлы»](docs/light-ru-icons.png)

<details>
<summary>Текст сбоку от значков, поиск и английский интерфейс</summary>

![Lunair Light с подписями и вкладкой «Пиры»](docs/light-ru-labels.png)

![Поиск с тестовыми результатами в Lunair Light](docs/light-ru-search.png)

![Lunair Light на английском, только значки](docs/light-en-icons.png)

![Lunair Light на английском с подписями](docs/light-en-labels.png)

![Поиск на английском в Lunair Light](docs/light-en-search.png)

</details>

## Lunair Dark

Графитовые панели и тёмное боковое меню. При выделении строки полоска прогресса становится белой.

![Lunair Dark со значками и вкладкой «Файлы»](docs/preview.png)

<details>
<summary>Текст сбоку от значков, поиск и английский интерфейс</summary>

![Lunair Dark с подписями и вкладкой «Пиры»](docs/ru-labels.png)

![Поиск с тестовыми результатами в Lunair Dark](docs/dark-ru-search.png)

![Lunair Dark на английском, только значки](docs/en-icons.png)

![Lunair Dark на английском с подписями](docs/en-labels.png)

![Поиск на английском в Lunair Dark](docs/dark-en-search.png)

</details>

*Все примеры отрисованы в Qt на тестовых данных. Нажмите на изображение, чтобы открыть его в полном размере.*

## Установка на macOS

1. Распакуйте скачанный ZIP. Сохраните файлы `.qbtheme` в постоянной папке. qBittorrent читает выбранный файл при каждом запуске.
2. Установите файлы `QBTLunair*.ttf` из папки `LunairNumerals` через приложение **«Шрифты»**. В архиве одной темы три шрифта, в общем архиве четыре. Если Lunair Dark уже установлена, для светлой темы достаточно добавить `QBTLunairLightGauges.ttf`.
3. В qBittorrent откройте **«Настройки» → «Поведение»**. Выберите цветовую схему из таблицы, включите пользовательскую тему и укажите соответствующий файл. Полностью завершите qBittorrent и откройте его снова.

| Цветовая схема | Файл темы | Шрифт для вкладки «Пиры» |
| --- | --- | --- |
| Светлая | [Lunair-Light.qbtheme](Lunair-Light.qbtheme) | QBTLunairLightGauges.ttf |
| Тёмная | [Lunair-Dark.qbtheme](Lunair-Dark.qbtheme) | QBTLunairGauges.ttf |

Обе темы используют `QBTLunairValues.ttf` и `QBTLunairActions.ttf`. Чтобы поменять тему, повторите шаг 3. Для возврата к стандартному оформлению отключите пользовательскую тему, выберите системную цветовую схему и перезапустите qBittorrent.

Открыть поиск можно через **«Вид» → «Поисковик»**.

## Совместимость

- **QBT Lunair Values** скрывает дробную часть процентов. Два шрифта **Gauges** рисуют полоски прогресса на вкладке «Пиры». Исходные значения и порядок сортировки сохраняются. [Как это работает](LunairNumerals/README.md)
- **QBT Lunair Actions** добавляет значки к русским командам меню. При смене языка или перевода часть значков может исчезнуть. У категории с названием команды может появиться значок этой команды. [Подробности](LunairNumerals/ACTIONS.md)
- Отступы и ширина столбцов рассчитаны на стандартный размер текста macOS. При смене версии Qt или масштаба интерфейса расположение элементов может отличаться. Темы предназначены для настольного клиента.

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
```

Сборщик проверяет SVG и ссылки на ресурсы перед заменой каждого файла темы. Тесты проверяют имена всех четырёх шрифтов и ссылки на них в стилях. Проверки числовых шрифтов охватывают значения от 0 до 100 с шагом в одну десятую для разделителей «,» и «.».

[Inter](https://github.com/rsms/inter) и производные шрифты QBT Lunair распространяются по лицензии [SIL Open Font License 1.1](LunairNumerals/OFL.txt).

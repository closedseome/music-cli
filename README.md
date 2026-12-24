# music-cli

CLI-утилита для фильтрации, анализа и сбора статистики по музыкальной библиотеке.  
**Репозиторий:** https://github.com/closedseome/music-cli

## Вариант и предметная область

* **Вариант:** 15 (`Closure_5` — «Музыкальная библиотека / Playlist Manager»)
* **Предметная область:** музыкальные треки и плейлисты (`title`, `genre`, `duration`, `bpm`).

## Формат входных данных

Выбран формат **JSON** (`list[dict]`), так как каждый трек представляет собой структурированную запись с несколькими разнотипными полями (строками и целыми числами).

Пример содержимого `data/tracks.json`:
```json
[
  {"title": "Ночной город", "genre": "rock", "duration": 210, "bpm": 120},
  {"title": "Медный закат", "genre": "jazz", "duration": 300, "bpm": 90}
]
```

## Структура проекта

```text
music-cli/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── data/
│   └── tracks.json
├── examples/
│   └── demo_usage.sh
├── src/
│   └── musiccli/
│       ├── __init__.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── track_filters.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── playlist.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
└── tests/
    ├── __init__.py
    ├── test_factories.py
    ├── test_decorators.py
    ├── test_analyzers.py
    └── test_pipeline.py
```

## Требования и установка

Для работы программы требуется:

- Python 3.9 или новее.
- Git.
- Внешние Python-зависимости не требуются.

### Клонирование репозитория

```bash
git clone https://github.com/closedseome/music-cli.git
cd music-cli
```

### Создание виртуального окружения

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Проверка установки

```bash
python --version
python main.py --help
```

### Запуск программы

```bash
python main.py -i data/tracks.json --mode stats
```
## Таблица аргументов CLI

| Аргумент | Короткий | Тип | Обязательный | По умолчанию | Описание |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `--input` | `-i` | `Path` | Да | — | Путь к входному JSON-файлу |
| `--output` | `-o` | `Path` | Нет | `data/output.json` | Путь к выходному JSON-файлу |
| `--mode` | `-m` | `str` | Нет | `process` | Режим работы (`process`, `analyze`, `stats`) |
| `--genre` | — | `str` | Нет | `None` | Фильтр по жанру трека |
| `--max-seconds` | — | `int` | Нет | `None` | Максимальная длительность трека в секундах |
| `--bpm-range` | — | `int int` | Нет | `None` | Диапазон темпа BPM (`MIN_BPM MAX_BPM`) |
| `--verbose` | `-v` | флаг | Нет | `False` | Подробное логирование вызовов фильтров |
| `--help` | `-h` | — | Нет | — | Вывод справки |

## Примеры запуска

```bash
# 1. Фильтрация по жанру и длительности с подробным логом
python3 main.py -i data/tracks.json -o data/output.json --genre rock --max-seconds 200 -v

# 2. Фильтрация по диапазону BPM в режиме анализатора (с историей операций)
python3 main.py -i data/tracks.json --bpm-range 90 130 --mode analyze

# 3. Просмотр сводной статистики по каталогу
python3 main.py -i data/tracks.json --mode stats

# 4. Запуск без фильтров (предупреждение, данные без изменений)
python3 main.py -i data/tracks.json --mode process
```

## Запуск тестов

```bash
python3 -m unittest discover tests -v
```

## Проверка негативных сценариев и логов

* `python3 main.py -i missing.json` -> сообщение об отсутствии файла, код выхода `1`
* `python3 main.py -i data/` -> сообщение, что путь является папкой, код выхода `1`
* `python3 main.py -i data/empty.json` -> предупреждение о пустом файле, код выхода `0`
* `python3 main.py -i data/broken.json` -> сообщение об ошибке формата JSON, код выхода `3`
* `python3 main.py -i data/tracks.json -o /root/out.json` -> сообщение об отсутствии прав на запись, код выхода `2`

## Автор

Аккаунт GitHub: `closedseome`, группа ИТ-5, Лабораторная работа №10.

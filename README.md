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
│   ├── tracks.json
│   ├── broken.json
│   └── empty.json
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
source .venv/bin/activate, если выполняется в Linux
.venv\Scripts\activate.bat, если выполняется в cmd Windows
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


## Отчёт о проверке

### 1. История Git

Команда:

```bash
git log --graph --oneline --all
```

Результат:

```text
* 0fc5275 (HEAD -> main, origin/main) docs: improve README and add test data
| *   d024048 (origin/feature/cli, origin/HEAD) Merge pull request #1 from closedseome/main
| |\
| |/
|/|
* | 4a7fc65 docs: add README with usage examples and argument reference
* | 356f485 Merge branch 'feature/cli'
|\|
| * 834a99a (feature/cli) chore: add sample input data
| * 503ab85 feat: add CLI interface and file IO with error handling
|/
*   25ff7c6 Merge branch 'feature/refactoring'
|\
| * 96e6fc9 (origin/feature/refactoring, feature/refactoring) test: add smoke tests for factories and pipeline
| * 9534f6f refactor: split LR8 code into modular package
|/
* 322c437 chore: initialize project with gitignore and license
```


### 2. Результат автоматического тестирования

Команда:

```bash
python3 -m unittest discover tests -v
```

Результат:

```text
test_call_and_history (test_analyzers.TestPlaylist.test_call_and_history) ... ok
test_str (test_analyzers.TestPlaylist.test_str) ... ok
test_count_calls_and_wraps (test_decorators.TestDecorators.test_count_calls_and_wraps) ... ok
test_log_calls (test_decorators.TestDecorators.test_log_calls) ... [LOG] Вызов 'add' с аргументами (2, 3), {}
[LOG] Результат: 5
ok
test_retry_success (test_decorators.TestDecorators.test_retry_success) ... ok
test_bpm_filter (test_factories.TestFactories.test_bpm_filter) ... ok
test_duration_filter (test_factories.TestFactories.test_duration_filter) ... ok
test_genre_filter (test_factories.TestFactories.test_genre_filter) ... ok
test_pipeline_order_and_empty (test_factories.TestFactories.test_pipeline_order_and_empty) ... ok
test_process_len_iter (test_pipeline.TestMusicPipeline.test_process_len_iter) ...   [шаг 1/2] genre_filter(rock): осталось 2
      -> Ночной город, Пульс трассы
  [шаг 2/2] duration_filter(<=200): осталось 1
      -> Пульс трассы
ok

----------------------------------------------------------------------
Ran 10 tests in 0.002s

OK
```

Все 10 тестов завершились успешно.

### 3. Проверка негативных сценариев

**Сценарий 1. Несуществующий входной файл**

Команда:

```bash
python3 main.py -i data/not_found.json -o data/output.json
```

Результат:

```text
Ошибка: входной файл 'data/not_found.json' не найден.
Код выхода: 1
```

**Сценарий 2. Повреждённый JSON**

Команда:

```bash
python3 main.py -i data/broken.json -o data/output.json
```

Результат:

```text
Ошибка формата данных в 'data/broken.json': Expecting property name enclosed in double quotes: line 1 column 3 (char 2)
Код выхода: 3
```

**Сценарий 3. Ошибка записи выходного файла**

Команда:

```bash
python3 main.py -i data/tracks.json -o /proc/music-cli/output.json
```

Результат:

```text
Предупреждение: фильтры не заданы — данные возвращены без изменений.
Ошибка ввода-вывода при записи в '/proc/music-cli/output.json': [Errno 2] No such file or directory: '/proc/music-cli'
Код выхода: 2
```

**Сценарий 4. Пустой входной файл**

Команда:

```bash
python3 main.py -i data/empty.json -o data/output.json
```

Результат:

```text
Предупреждение: файл 'data/empty.json' пуст. Продолжаем работу с пустым списком.
Предупреждение: фильтры не заданы — данные возвращены без изменений.
Готово! Обработано треков: 0. Результат в 'data/output.json'.
Код выхода: 0
```

### 4. Пример журнала приложения

Команда:

```bash
tail -n 8 data/app.log
```

Результат:

```text
[2026-12-24 10:04:26] [ERROR] Ошибка ввода-вывода при записи в '/proc/music-cli/output.json': [Errno 2] No such file or directory: '/proc/music-cli'
[2026-12-24 10:05:03] [INFO] Запуск music-cli v1.0.0
[2026-12-24 10:05:03] [INFO] Аргументы: input=data/empty.json, output=data/output.json, mode=process, genre=None, max_seconds=None, bpm_range=None, verbose=False
[2026-12-24 10:05:03] [WARNING] Предупреждение: файл 'data/empty.json' пуст. Продолжаем работу с пустым списком.
[2026-12-24 10:05:03] [INFO] Загружен файл: data/empty.json (0 треков)
[2026-12-24 10:05:03] [WARNING] Предупреждение: фильтры не заданы — данные возвращены без изменений.
[2026-12-24 10:05:03] [INFO] Результат сохранён: data/output.json (0 треков)
[2026-12-24 10:05:03] [INFO] Завершение работы
```

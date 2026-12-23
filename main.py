#!/usr/bin/env python3
"""Точка входа CLI-утилиты music-cli (ЛР 10, вариант 15 / Closure_5)."""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Dict, List

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from musiccli import __version__
from musiccli.analyzers import Playlist
from musiccli.decorators import count_calls, log_calls
from musiccli.factories import (
    create_bpm_filter,
    create_duration_filter,
    create_genre_filter,
)
from musiccli.pipeline import MusicPipeline

Track = Dict[str, Any]
LOG_PATH = Path("data") / "app.log"

def write_log(message: str, level: str = "INFO") -> None:
    """Записывает строку в журнал data/app.log в режиме дозаписи."""
    try:
        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with LOG_PATH.open("a", encoding="utf-8") as log_file:
            log_file.write(f"[{timestamp}] [{level}] {message}\n")
    except OSError:
        pass

def load_data(filepath: Path) -> List[Track]:
    """Читает JSON-файл с треками и обрабатывает ошибки чтения/формата."""
    if not filepath.exists():
        msg = f"Ошибка: входной файл '{filepath}' не найден."
        print(msg, file=sys.stderr)
        write_log(msg, "ERROR")
        sys.exit(1)

    if not filepath.is_file():
        msg = f"Ошибка: указанный путь '{filepath}' является папкой, а не файлом."
        print(msg, file=sys.stderr)
        write_log(msg, "ERROR")
        sys.exit(1)

    try:
        raw_text = filepath.read_text(encoding="utf-8")
    except PermissionError:
        msg = f"Ошибка: нет прав на чтение файла '{filepath}'."
        print(msg, file=sys.stderr)
        write_log(msg, "ERROR")
        sys.exit(1)
    except UnicodeDecodeError as e:
        msg = f"Ошибка кодировки при чтении '{filepath}': {e}"
        print(msg, file=sys.stderr)
        write_log(msg, "ERROR")
        sys.exit(3)

    if not raw_text.strip():
        warn = f"Предупреждение: файл '{filepath}' пуст. Продолжаем работу с пустым списком."
        print(warn)
        write_log(warn, "WARNING")
        return []

    try:
        data = json.loads(raw_text)
        if not isinstance(data, list) or not all(isinstance(item, dict) for item in data):
            raise ValueError("Корневой элемент JSON должен быть списком объектов (треков).")
        return data
    except (json.JSONDecodeError, ValueError) as e:
        msg = f"Ошибка формата данных в '{filepath}': {e}"
        print(msg, file=sys.stderr)
        write_log(msg, "ERROR")
        sys.exit(3)

def save_data(filepath: Path, data: List[Track]) -> None:
    """Сохраняет обработанный список треков в JSON-файл."""
    try:
        filepath.parent.mkdir(parents=True, exist_ok=True)
        serialized = json.dumps(data, ensure_ascii=False, indent=2)
        filepath.write_text(serialized + "\n", encoding="utf-8")
    except PermissionError:
        msg = f"Ошибка: нет прав на запись в '{filepath}'."
        print(msg, file=sys.stderr)
        write_log(msg, "ERROR")
        sys.exit(2)
    except OSError as e:
        msg = f"Ошибка ввода-вывода при записи в '{filepath}': {e}"
        print(msg, file=sys.stderr)
        write_log(msg, "ERROR")
        sys.exit(2)

def build_filters(args: argparse.Namespace) -> List[Callable[[List[Track]], List[Track]]]:
    """Собирает список фильтров из переданных аргументов командной строки."""
    filters: List[Callable[[List[Track]], List[Track]]] = []
    if args.genre is not None:
        filters.append(create_genre_filter(args.genre))
    if args.max_seconds is not None:
        filters.append(create_duration_filter(args.max_seconds))
    if args.bpm_range is not None:
        min_bpm, max_bpm = args.bpm_range
        filters.append(create_bpm_filter(min_bpm, max_bpm))

    if args.verbose:
        filters = [log_calls(count_calls(f)) for f in filters]
    return filters

def mode_process(tracks: List[Track], args: argparse.Namespace) -> List[Track]:
    """Режим process: прогоняет треки через MusicPipeline и возвращает результат."""
    filters = build_filters(args)
    if not filters:
        warn = "Предупреждение: фильтры не заданы — данные возвращены без изменений."
        print(warn)
        write_log(warn, "WARNING")
        return tracks

    pipeline = MusicPipeline(filters)
    current = list(tracks)
    for f in pipeline:
        name = getattr(f, "__name__", str(f))
        current = f(current)
        write_log(f"Применён фильтр {name}: осталось {len(current)} треков", "INFO")
    return current

def mode_analyze(tracks: List[Track], args: argparse.Namespace) -> List[Track]:
    """Режим analyze: применяет фильтры через класс Playlist и выводит историю."""
    playlist = Playlist(tracks)
    print(f"До обработки: {playlist}")
    filters = build_filters(args)
    if not filters:
        warn = "Предупреждение: фильтры не заданы — история операций пуста."
        print(warn)
        write_log(warn, "WARNING")

    for f in filters:
        playlist(f)
        write_log(
            f"Анализатор применил {getattr(f, '__name__', str(f))}: осталось {len(playlist)} треков",
            "INFO",
        )

    print(f"После обработки: {playlist}")
    print(f"Итоговый размер: {len(playlist)} треков")
    print(f"История операций: {playlist.history()}")
    return playlist.tracks

def mode_stats(tracks: List[Track], args: argparse.Namespace) -> List[Track]:
    """Режим stats: выводит сводную статистику по музыкальному каталогу."""
    if not tracks:
        print("Каталог пуст: статистика недоступна.")
        write_log("Запрошена статистика для пустого каталога", "INFO")
        return tracks

    genres = sorted({str(t.get("genre", "unknown")) for t in tracks})
    durations = [int(t.get("duration", 0)) for t in tracks]
    bpms = [int(t.get("bpm", 0)) for t in tracks]
    total_sec = sum(durations)

    print("=== Статистика музыкального каталога ===")
    print(f"Всего треков:        {len(tracks)}")
    print(f"Уникальные жанры:    {len(genres)} ({', '.join(genres)})")
    print(f"Диапазон длит. (с):  {min(durations)} — {max(durations)} (всего {total_sec} с)")
    print(f"Диапазон темпа BPM:  {min(bpms)} — {max(bpms)}")
    write_log(f"Выведена статистика по {len(tracks)} трекам", "INFO")
    return tracks

def parse_args() -> argparse.Namespace:
    """Настраивает и разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        prog="music-cli",
        description=f"CLI-утилита управления музыкальной библиотекой (v{__version__}, Closure_5).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Примеры запуска:\n"
            "  python3 main.py -i data/tracks.json -o data/output.json --genre rock -v\n"
            "  python3 main.py -i data/tracks.json --max-seconds 210 --bpm-range 90 130\n"
            "  python3 main.py -i data/tracks.json --genre jazz --mode analyze\n"
            "  python3 main.py -i data/tracks.json --mode stats"
        ),
    )
    parser.add_argument(
        "-i", "--input",
        type=Path,
        required=True,
        help="Путь к входному JSON-файлу со списком треков (обязательный)",
    )
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=Path("data") / "output.json",
        help="Путь к выходному JSON-файлу (по умолчанию: data/output.json)",
    )
    parser.add_argument(
        "-m", "--mode",
        type=str,
        choices=["process", "analyze", "stats"],
        default="process",
        help="Режим работы: process, analyze или stats (по умолчанию: process)",
    )
    parser.add_argument(
        "--genre",
        type=str,
        default=None,
        help="Фильтр по жанру трека (например, rock, jazz, electronic)",
    )
    parser.add_argument(
        "--max-seconds",
        type=int,
        default=None,
        help="Максимальная длительность трека в секундах",
    )
    parser.add_argument(
        "--bpm-range",
        nargs=2,
        type=int,
        metavar=("MIN_BPM", "MAX_BPM"),
        default=None,
        help="Диапазон темпа BPM: два целых числа (минимум и максимум)",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Подробный вывод с логированием вызовов фильтров",
    )
    return parser.parse_args()

def main() -> int:
    """Главная функция CLI-приложения."""
    args = parse_args()
    write_log(f"Запуск music-cli v{__version__}", "INFO")
    write_log(
        f"Аргументы: input={args.input}, output={args.output}, mode={args.mode}, "
        f"genre={args.genre}, max_seconds={args.max_seconds}, "
        f"bpm_range={args.bpm_range}, verbose={args.verbose}",
        "INFO",
    )

    tracks = load_data(args.input)
    write_log(f"Загружен файл: {args.input} ({len(tracks)} треков)", "INFO")

    handlers = {
        "process": mode_process,
        "analyze": mode_analyze,
        "stats": mode_stats,
    }
    result = handlers[args.mode](tracks, args)

    save_data(args.output, result)
    write_log(f"Результат сохранён: {args.output} ({len(result)} треков)", "INFO")
    print(f"Готово! Обработано треков: {len(result)}. Результат в '{args.output}'.")
    write_log("Завершение работы", "INFO")
    return 0

if __name__ == "__main__":
    sys.exit(main())

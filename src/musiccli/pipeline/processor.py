"""Класс-конвейер для последовательной фильтрации треков (Задание 4 ЛР 8)."""

from typing import Any, Callable, Dict, Iterator, List

Track = Dict[str, Any]

def format_track_titles(tracks: List[Track]) -> str:
    """Возвращает названия треков одной строкой через запятую."""
    return ", ".join(t.get("title", "?") for t in tracks) or "(пусто)"

class MusicPipeline:
    """Конвейер: применяет список фильтров последовательно с логированием шагов."""

    def __init__(self, filters: List[Callable[[List[Track]], List[Track]]]) -> None:
        self._filters = list(filters)

    def process(self, tracks: List[Track]) -> List[Track]:
        """Применяет все фильтры по порядку, печатая промежуточный результат."""
        current = list(tracks)
        total = len(self._filters)
        for step, f in enumerate(self._filters, 1):
            name = getattr(f, "__name__", str(f))
            current = f(current)
            print(f"  [шаг {step}/{total}] {name}: осталось {len(current)}")
            print(f"      -> {format_track_titles(current)}")
        return current

    def __len__(self) -> int:
        return len(self._filters)

    def __iter__(self) -> Iterator[Callable[[List[Track]], List[Track]]]:
        return iter(self._filters)

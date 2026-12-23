"""Класс-анализатор плейлиста: хранит треки и историю фильтров (Задание 3 ЛР 8)."""

from typing import Any, Callable, Dict, List

Track = Dict[str, Any]

class Playlist:
    """Плейлист: хранит список треков и историю применённых фильтров."""

    def __init__(self, tracks: List[Track]) -> None:
        self._tracks: List[Track] = list(tracks)
        self._history: List[str] = []

    def __call__(self, filter_func: Callable[[List[Track]], List[Track]]) -> None:
        """Применяет фильтр к трекам, мутирует объект и записывает имя фильтра в историю."""
        self._tracks = filter_func(self._tracks)
        name = getattr(filter_func, "__name__", str(filter_func))
        self._history.append(name)

    def __len__(self) -> int:
        return len(self._tracks)

    def __str__(self) -> str:
        preview = ", ".join(t.get("title", "?") for t in self._tracks[:3])
        return f"Плейлист ({len(self._tracks)} треков): [{preview}]"

    def history(self) -> List[str]:
        """Возвращает копию списка имён применённых фильтров."""
        return list(self._history)

    @property
    def tracks(self) -> List[Track]:
        """Возвращает копию текущего списка треков."""
        return list(self._tracks)

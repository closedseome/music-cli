"""Фабрики фильтров музыкальных треков через замыкания (Задание 1 ЛР 8)."""

from typing import Any, Callable, Dict, List

Track = Dict[str, Any]
TrackFilter = Callable[[List[Track]], List[Track]]

def create_genre_filter(genre: str) -> TrackFilter:
    """Возвращает фильтр, оставляющий треки заданного жанра."""
    def genre_filter(tracks: List[Track]) -> List[Track]:
        return [t for t in tracks if t.get("genre") == genre]
    genre_filter.__name__ = f"genre_filter({genre})"
    return genre_filter

def create_duration_filter(max_seconds: int) -> TrackFilter:
    """Возвращает фильтр, оставляющий треки длительностью не более max_seconds."""
    def duration_filter(tracks: List[Track]) -> List[Track]:
        return [t for t in tracks if t.get("duration", 0) <= max_seconds]
    duration_filter.__name__ = f"duration_filter(<={max_seconds})"
    return duration_filter

def create_bpm_filter(min_bpm: int, max_bpm: int) -> TrackFilter:
    """Возвращает фильтр, оставляющий треки с BPM в диапазоне [min_bpm, max_bpm]."""
    def bpm_filter(tracks: List[Track]) -> List[Track]:
        return [t for t in tracks if min_bpm <= t.get("bpm", 0) <= max_bpm]
    bpm_filter.__name__ = f"bpm_filter({min_bpm}-{max_bpm})"
    return bpm_filter

def create_pipeline(filters: List[TrackFilter]) -> TrackFilter:
    """Возвращает функцию, применяющую список фильтров последовательно (слева направо)."""
    def pipeline(tracks: List[Track]) -> List[Track]:
        current = tracks
        for f in filters:
            current = f(current)
        return current
    return pipeline

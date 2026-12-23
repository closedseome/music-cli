"""Дымовые тесты для пакета фабрик фильтров."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from musiccli.factories import (
    create_bpm_filter,
    create_duration_filter,
    create_genre_filter,
    create_pipeline,
)

TRACKS = [
    {"title": "Ночной город", "genre": "rock", "duration": 210, "bpm": 120},
    {"title": "Медный закат", "genre": "jazz", "duration": 300, "bpm": 90},
    {"title": "Пульс трассы", "genre": "rock", "duration": 150, "bpm": 140},
]

class TestFactories(unittest.TestCase):
    def test_genre_filter(self):
        f = create_genre_filter("rock")
        self.assertEqual(len(f(TRACKS)), 2)

    def test_duration_filter(self):
        f = create_duration_filter(210)
        self.assertEqual(len(f(TRACKS)), 2)

    def test_bpm_filter(self):
        f = create_bpm_filter(90, 125)
        self.assertEqual(len(f(TRACKS)), 2)

    def test_pipeline_order_and_empty(self):
        pipe = create_pipeline([create_genre_filter("rock"), create_duration_filter(200)])
        res = pipe(TRACKS)
        self.assertEqual(len(res), 1)
        self.assertEqual(res[0]["title"], "Пульс трассы")
        self.assertEqual(pipe([]), [])

if __name__ == "__main__":
    unittest.main()

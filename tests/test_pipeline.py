"""Дымовые тесты для пакета конвейера."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from musiccli.factories import create_duration_filter, create_genre_filter
from musiccli.pipeline import MusicPipeline

TRACKS = [
    {"title": "Ночной город", "genre": "rock", "duration": 210, "bpm": 120},
    {"title": "Пульс трассы", "genre": "rock", "duration": 150, "bpm": 140},
]

class TestMusicPipeline(unittest.TestCase):
    def test_process_len_iter(self):
        filters = [create_genre_filter("rock"), create_duration_filter(200)]
        pipe = MusicPipeline(filters)
        self.assertEqual(len(pipe), 2)
        self.assertEqual(list(pipe), filters)
        result = pipe.process(TRACKS)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["title"], "Пульс трассы")

if __name__ == "__main__":
    unittest.main()

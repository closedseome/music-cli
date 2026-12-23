"""Дымовые тесты для пакета анализаторов."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from musiccli.analyzers import Playlist
from musiccli.factories import create_genre_filter

TRACKS = [
    {"title": "Ночной город", "genre": "rock", "duration": 210, "bpm": 120},
    {"title": "Медный закат", "genre": "jazz", "duration": 300, "bpm": 90},
]

class TestPlaylist(unittest.TestCase):
    def test_call_and_history(self):
        pl = Playlist(TRACKS)
        self.assertEqual(len(pl), 2)
        pl(create_genre_filter("rock"))
        self.assertEqual(len(pl), 1)
        self.assertEqual(pl.history(), ["genre_filter(rock)"])

    def test_str(self):
        pl = Playlist(TRACKS)
        self.assertIn("Ночной город", str(pl))

if __name__ == "__main__":
    unittest.main()

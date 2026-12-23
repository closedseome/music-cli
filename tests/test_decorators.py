"""Дымовые тесты для пакета декораторов."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from musiccli.decorators import count_calls, log_calls, retry

class TestDecorators(unittest.TestCase):
    def test_count_calls_and_wraps(self):
        @count_calls
        def sample(x):
            """Документация."""
            return x + 1

        sample(1)
        sample(2)
        self.assertEqual(sample.call_count, 2)
        self.assertEqual(sample.__name__, "sample")

    def test_log_calls(self):
        @log_calls
        def add(a, b):
            return a + b

        self.assertEqual(add(2, 3), 5)

    def test_retry_success(self):
        state = {"tries": 0}

        @retry(times=3)
        def flaky():
            state["tries"] += 1
            if state["tries"] < 2:
                raise RuntimeError("boom")
            return "ok"

        self.assertEqual(flaky(), "ok")

if __name__ == "__main__":
    unittest.main()

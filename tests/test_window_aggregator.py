"""Tests for tumbling windows."""

import unittest

from tidepool.transform.window_aggregator import TumblingWindow


class TumblingWindowTest(unittest.TestCase):
    # TODO(P1): cover out-of-order arrival sequences
    def test_add(self):
        window = TumblingWindow(60)
        window.add(61, 2)
        self.assertEqual(window.flush(), {1: 2})


if __name__ == "__main__":
    unittest.main()

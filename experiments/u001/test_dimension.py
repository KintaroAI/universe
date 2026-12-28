import unittest
from math import log2

from dimension import ball_counts, grid_neighbors, slope


class DimensionTests(unittest.TestCase):
    def test_path_from_end_and_interior(self):
        def path(v):
            return (i for i in (v - 1, v + 1) if 0 <= i <= 12)

        self.assertEqual(ball_counts(path, 0, 4), [1, 2, 3, 4, 5])
        interior = ball_counts(path, 6, 6)
        self.assertEqual(interior, [1, 3, 5, 7, 9, 11, 13])
        self.assertAlmostEqual(slope(interior, 2), log2(9 / 5))

    def test_duplicate_edges_and_isolated_vertices(self):
        graph = {"a": ["b", "b", "a"], "b": ["a"], "c": []}
        self.assertEqual(ball_counts(graph.get, "a", 3), [1, 2, 2, 2])
        self.assertIsNone(slope(ball_counts(graph.get, "c", 3), 1))

    def test_wraparound_and_saturation_at_outer_radius(self):
        counts = ball_counts(grid_neighbors(4), (3, 3), 5)
        self.assertEqual(counts, [1, 5, 11, 15, 16, 16])
        self.assertIsNone(slope(counts, 2))
        self.assertIsNotNone(slope(counts, 1))

    def test_missing_lookahead_is_an_error(self):
        with self.assertRaises(ValueError):
            slope([1, 3, 5], 1)
        with self.assertRaises(ValueError):
            slope([1, 3, 5], 0)


if __name__ == "__main__":
    unittest.main()

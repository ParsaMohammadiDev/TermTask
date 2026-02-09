import unittest

from src.python.termtask.util.datastructures.intervaltree.intervaltree import IntervalTree

class TestIntervalTree(unittest.TestCase):
    def setUp(self):
        self.tree = IntervalTree()

    def test_initial_state(self):
        self.assertIsNone(self.tree.root)
        self.assertEqual(len(self.tree), 0)

    def test_insert_single_interval(self):
        self.tree.insert(1, 5, 'A')
        self.assertEqual(len(self.tree), 1)
        self.assertIsNotNone(self.tree.root)
        self.assertEqual(self.tree.root.low, 1)
        self.assertEqual(self.tree.root.high, 5)
        self.assertEqual(self.tree.root.key, 'A')
        self.assertEqual(self.tree.root.max, 5)

    def test_insert_multiple_intervals(self):
        self.tree.insert(5, 10, 'A')
        self.tree.insert(2, 6, 'B')
        self.tree.insert(8, 12, 'C')
        self.assertEqual(len(self.tree), 3)

    def test_insert_invalid_interval(self):
        with self.assertRaises(ValueError) as context:
            self.tree.insert(10, 5, 'A')
        self.assertEqual(str(context.exception), 'invalid interval')

    def test_max_update_after_insert(self):
        self.tree.insert(5, 10, 'A')
        self.tree.insert(2, 6, 'B')
        self.tree.insert(8, 15, 'C')
        self.assertEqual(self.tree.root.max, 15)

    def test_delete_single_node(self):
        self.tree.insert(5, 10, 'A')
        self.tree.delete(5, 10)
        self.assertIsNone(self.tree.root)
        self.assertEqual(len(self.tree), 0)

    def test_delete_leaf_node(self):
        self.tree.insert(5, 10, 'A')
        self.tree.insert(2, 6, 'B')
        self.tree.insert(8, 12, 'C')
        self.tree.delete(2, 6)
        self.assertEqual(len(self.tree), 2)

    def test_delete_node_with_one_child(self):
        self.tree.insert(5, 10, 'A')
        self.tree.insert(2, 6, 'B')
        self.tree.delete(5, 10)
        self.assertEqual(len(self.tree), 1)
        self.assertEqual(self.tree.root.low, 2)

    def test_delete_node_with_two_children(self):
        self.tree.insert(5, 10, 'A')
        self.tree.insert(2, 6, 'B')
        self.tree.insert(8, 12, 'C')
        self.tree.delete(5, 10)
        self.assertEqual(len(self.tree), 2)

    def test_delete_from_empty_tree(self):
        with self.assertRaises(ValueError) as context:
            self.tree.delete(5, 10)
        self.assertEqual(str(context.exception), 'empty tree')

    def test_delete_invalid_interval(self):
        self.tree.insert(5, 10, 'A')
        with self.assertRaises(ValueError) as context:
            self.tree.delete(10, 5)
        self.assertEqual(str(context.exception), 'invalid interval')

    def test_delete_nonexistent_interval(self):
        self.tree.insert(5, 10, 'A')
        with self.assertRaises(ValueError) as context:
            self.tree.delete(5, 15)
        self.assertIn("doesn't exist", str(context.exception))

    def test_find_overlaps_no_overlap(self):
        self.tree.insert(5, 10, 'A')
        self.tree.insert(15, 20, 'B')
        results = self.tree.find_overlaps(11, 14)
        self.assertEqual(len(results), 0)

    def test_find_overlaps_single_overlap(self):
        self.tree.insert(5, 10, 'A')
        self.tree.insert(15, 20, 'B')
        results = self.tree.find_overlaps(8, 12)
        self.assertEqual(len(results), 1)
        self.assertIn((5, 10, 'A'), results)

    def test_find_overlaps_multiple_overlaps(self):
        self.tree.insert(5, 10, 'A')
        self.tree.insert(8, 15, 'B')
        self.tree.insert(12, 20, 'C')
        results = self.tree.find_overlaps(9, 16)
        self.assertEqual(len(results), 3)

    def test_find_overlaps_exact_match(self):
        self.tree.insert(5, 10, 'A')
        results = self.tree.find_overlaps(5, 10)
        self.assertEqual(len(results), 1)
        self.assertIn((5, 10, 'A'), results)

    def test_find_overlaps_touching_endpoints(self):
        self.tree.insert(5, 10, 'A')
        results = self.tree.find_overlaps(10, 15)
        self.assertEqual(len(results), 1)

    def test_find_overlaps_invalid_interval(self):
        with self.assertRaises(ValueError) as context:
            self.tree.find_overlaps(10, 5)
        self.assertEqual(str(context.exception), 'invalid interval')

    def test_find_overlaps_empty_tree(self):
        results = self.tree.find_overlaps(5, 10)
        self.assertEqual(len(results), 0)

    def test_complex_tree_operations(self):
        intervals = [(15, 20, 'A'), (10, 30, 'B'), (17, 19, 'C'),
                     (5, 20, 'D'), (12, 15, 'E'), (30, 40, 'F')]

        for low, high, key in intervals:
            self.tree.insert(low, high, key)

        self.assertEqual(len(self.tree), 6)

        overlaps = self.tree.find_overlaps(16, 21)
        self.assertGreater(len(overlaps), 0)

        self.tree.delete(15, 20)
        self.assertEqual(len(self.tree), 5)

        overlaps_after_delete = self.tree.find_overlaps(16, 21)
        self.assertIsInstance(overlaps_after_delete, list)

    def test_max_propagation_after_delete(self):
        self.tree.insert(5, 10, 'A')
        self.tree.insert(2, 6, 'B')
        self.tree.insert(8, 15, 'C')
        initial_max = self.tree.root.max

        self.tree.delete(8, 15)
        self.assertLessEqual(self.tree.root.max, initial_max)

    def test_insert_with_same_low_different_high(self):
        self.tree.insert(5, 10, 'A')
        self.tree.insert(5, 15, 'B')
        self.assertEqual(len(self.tree), 2)

    def test_point_intervals(self):
        self.tree.insert(5, 5, 'A')
        self.tree.insert(10, 10, 'B')
        self.assertEqual(len(self.tree), 2)

        results = self.tree.find_overlaps(5, 5)
        self.assertEqual(len(results), 1)

    def test_nested_intervals(self):
        self.tree.insert(1, 20, 'A')
        self.tree.insert(5, 15, 'B')
        self.tree.insert(8, 10, 'C')

        results = self.tree.find_overlaps(9, 9)
        self.assertEqual(len(results), 3)

if __name__ == '__main__':
    unittest.main()
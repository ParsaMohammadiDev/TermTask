import unittest

from src.python.termtask.util.datastructures.btree.btree import BTree

class TestBTree(unittest.TestCase):
    def test_insert_single_element(self):
        btree = BTree(3)
        btree.insert(10)
        self.assertEqual(btree.search(10), 10)

    def test_insert_multiple_elements_no_split(self):
        btree = BTree(3)
        keys = [10, 20, 5, 15]
        for key in keys:
            btree.insert(key)

        for key in keys:
            self.assertEqual(btree.search(key), key)

    def test_insert_causes_root_split(self):
        btree = BTree(3)  # order 3: max 5 keys before split
        keys = [10, 20, 30, 40, 50, 60]

        for key in keys:
            btree.insert(key)

        for key in keys:
            self.assertEqual(btree.search(key), key)

    def test_insert_many_elements(self):
        btree = BTree(3)
        keys = list(range(1, 31))

        for key in keys:
            btree.insert(key)

        for key in keys:
            self.assertEqual(btree.search(key), key)

    def test_insert_reverse_order(self):
        btree = BTree(3)
        keys = list(range(20, 0, -1))

        for key in keys:
            btree.insert(key)

        for key in keys:
            self.assertEqual(btree.search(key), key)

    def test_insert_random_order(self):
        btree = BTree(4)
        keys = [15, 3, 27, 8, 42, 19, 1, 33, 11, 25, 7, 50, 2, 18, 30]

        for key in keys:
            btree.insert(key)

        for key in keys:
            self.assertEqual(btree.search(key), key)

    def test_insert_duplicates(self):
        btree = BTree(3)
        btree.insert(10)
        btree.insert(20)
        btree.insert(10)  # duplicate

        self.assertEqual(btree.search(10), 10)
        self.assertEqual(btree.search(20), 20)

    def test_search_nonexistent_key(self):
        btree = BTree(3)
        keys = [10, 20, 30, 40, 50]

        for key in keys:
            btree.insert(key)

        self.assertEqual(btree.search(25), -1)
        self.assertEqual(btree.search(100), -1)
        self.assertEqual(btree.search(1), -1)

    def test_search_empty_tree(self):
        btree = BTree(3)
        self.assertEqual(btree.search(10), -1)

    def test_delete_from_leaf(self):
        btree = BTree(3)
        keys = [10, 20, 30, 40, 50]

        for key in keys:
            btree.insert(key)

        btree.delete(10)
        self.assertEqual(btree.search(10), -1)

        # Other keys should still be present
        for key in [20, 30, 40, 50]:
            self.assertEqual(btree.search(key), key)

    def test_delete_from_internal_node(self):
        btree = BTree(3)
        keys = list(range(1, 21))

        for key in keys:
            btree.insert(key)

        btree.delete(10)
        self.assertEqual(btree.search(10), -1)

        # Verify other keys are still present
        for key in [k for k in keys if k != 10]:
            self.assertEqual(btree.search(key), key)

    def test_delete_causes_merge(self):
        btree = BTree(3)
        keys = [10, 20, 30, 40, 50, 60, 70]

        for key in keys:
            btree.insert(key)

        btree.delete(70)
        btree.delete(60)
        btree.delete(50)

        self.assertEqual(btree.search(70), -1)
        self.assertEqual(btree.search(60), -1)
        self.assertEqual(btree.search(50), -1)

        for key in [10, 20, 30, 40]:
            self.assertEqual(btree.search(key), key)

    def test_delete_causes_borrow_from_sibling(self):
        btree = BTree(3)
        keys = list(range(1, 16))

        for key in keys:
            btree.insert(key)

        btree.delete(1)
        self.assertEqual(btree.search(1), -1)

        # Verify other keys are still present
        for key in range(2, 16):
            self.assertEqual(btree.search(key), key)

    def test_delete_all_elements(self):
        btree = BTree(3)
        keys = [10, 20, 30, 40, 50]

        for key in keys:
            btree.insert(key)

        for key in keys:
            btree.delete(key)
            self.assertEqual(btree.search(key), -1)

        self.assertEqual(btree.search(10), -1)

    def test_delete_nonexistent_key(self):
        btree = BTree(3)
        keys = [10, 20, 30]

        for key in keys:
            btree.insert(key)

        with self.assertRaises(KeyError):
            btree.delete(40)

    def test_delete_from_empty_tree(self):
        btree = BTree(3)

        with self.assertRaises(KeyError):
            btree.delete(10)

    def test_insert_delete_insert(self):
        btree = BTree(3)

        btree.insert(10)
        self.assertEqual(btree.search(10), 10)

        btree.delete(10)
        self.assertEqual(btree.search(10), -1)

        btree.insert(10)
        self.assertEqual(btree.search(10), 10)

    def test_large_tree_operations(self):
        btree = BTree(5)
        keys = list(range(1, 101))

        for key in keys:
            btree.insert(key)

        for key in keys:
            self.assertEqual(btree.search(key), key)

        for key in keys[::2]:
            btree.delete(key)

        for key in keys[::2]:
            self.assertEqual(btree.search(key), -1)

        for key in keys[1::2]:
            self.assertEqual(btree.search(key), key)

    def test_different_tree_orders(self):
        for order in [2, 3, 4, 5, 10]:
            btree = BTree(order)
            keys = list(range(1, 31))

            for key in keys:
                btree.insert(key)

            for key in keys:
                self.assertEqual(btree.search(key), key)

    def test_negative_numbers(self):
        btree = BTree(3)
        keys = [-50, -30, -10, 0, 10, 30, 50]

        for key in keys:
            btree.insert(key)

        for key in keys:
            self.assertEqual(btree.search(key), key)

        btree.delete(-30)
        self.assertEqual(btree.search(-30), -1)

    def test_stress_insert_delete(self):
        btree = BTree(4)

        for i in range(1, 51):
            btree.insert(i)

        for i in range(1, 26):
            btree.delete(i)

        for i in range(51, 76):
            btree.insert(i)

        for i in range(26, 76):
            self.assertEqual(btree.search(i), i)

        for i in range(1, 26):
            self.assertEqual(btree.search(i), -1)

if __name__ == '__main__':
    unittest.main()
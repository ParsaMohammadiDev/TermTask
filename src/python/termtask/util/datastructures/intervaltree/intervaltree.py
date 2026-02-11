from src.python.termtask.util.datastructures.intervaltree.intervaltreenode import IntervalTreeNode

class IntervalTree:
    def __init__(self):
        self.root : IntervalTreeNode | None = None
        self.size = 0

    def insert(self, low : int, high : int, key : any) -> None:
        if self._is_invalid_interval(low, high):
            raise ValueError('invalid interval')

        self.root = self._insert(self.root, low, high, key)
        self.size += 1

    def _insert(self, root : IntervalTreeNode, low : int, high : int, key : any) -> IntervalTreeNode:
        if root is None:
            return IntervalTreeNode(low, high, key)
        elif low < root.low:
            root.left_child = self._insert(root.left_child, low, high, key)
        else:
            root.right_child = self._insert(root.right_child, low, high, key)

        root.update_max()
        return root

    def delete(self, low : int, high : int) -> None:
        if self._is_invalid_interval(low, high):
            raise ValueError('invalid interval')

        if self.root is None:
            raise ValueError('empty tree')

        self.root = self._delete(self.root, low, high)
        self.size -= 1

    def _delete(self, root : IntervalTreeNode, low : int, high : int) -> IntervalTreeNode | None:
        # find the node
        if root is None:
            return None
        elif low < root.low:
            root.left_child = self._delete(root.left_child, low, high)
        elif low > root.low:
            root.right_child = self._delete(root.right_child, low, high)
        elif high != root.high:
            raise ValueError(f"given interval [{low}, {high}] doesn't exist")
        else:
            return self._delete_node(root)

        root.update_max()
        return root

    def _delete_node(self, root : IntervalTreeNode) -> IntervalTreeNode | None:
        if not root.left_child and not root.right_child:
            return None
        elif not root.left_child:
            return root.right_child
        elif not root.right_child:
            return root.left_child

        successor = self._find_successor(root)
        root.low = successor.low
        root.high = successor.high
        root.key = successor.key
        root.right_child = self._delete(root.right_child, successor.low, successor.high)
        root.update_max()
        return root

    @staticmethod
    def _find_successor(root : IntervalTreeNode) -> IntervalTreeNode:
        right_subtree = root.right_child
        while right_subtree.left_child:
            right_subtree = right_subtree.left_child

        return right_subtree

    def find_overlaps(self, low : int, high : int) -> list[tuple[int, int, any]]:
        if self._is_invalid_interval(low, high):
            raise ValueError('invalid interval')

        results = []
        self._find_overlaps(self.root, low, high, results)
        return results

    def _find_overlaps(self, root : IntervalTreeNode, low : int, high : int, results : list[tuple[int, int, any]]) -> None:
        if root is None:
            return

        # check if current node overlaps
        if self._has_overlap(root.low, root.high, low, high):
            results.append((root.low, root.high, root.key))

        # explore left tree
        if root.left_child and root.left_child.max >= low:
            self._find_overlaps(root.left_child, low, high, results)

        # explore right tree
        if root.right_child and root.low <= high:
            self._find_overlaps(root.right_child, low, high, results)

    @staticmethod
    def _has_overlap(low_a : int, high_a : int, low_b : int, high_b: int) -> bool:
        return low_a <= high_b and low_b <= high_a

    @staticmethod
    def _is_invalid_interval(low: int, high: int) -> bool:
        return low > high

    def __len__(self) -> int:
        return self.size

    def __repr__(self) -> str:
        if self.root is None:
            return "IntervalTree(empty)"

        result = f"IntervalTree(size = {self.size})\n"
        result += repr(self.root)
        return result
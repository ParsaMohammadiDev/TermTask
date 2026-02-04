from intervaltreenode import IntervalTreeNode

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

    @staticmethod
    def _is_invalid_interval(low: int, high: int) -> bool:
        return low > high

    def __len__(self) -> int:
        return self.size
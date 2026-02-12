from src.python.termtask.util.datastructures.segmenttree.segmentreenode import SegmentTreeNode

class SegmentTree:
    def __init__(self):
        self.NON_EXISTING_TASK_ERROR = 'task not found'
        self.INVALID_RANGE_ERROR = 'invalid ID range'
        self.MIN_ID = -10 ** 9
        self.MAX_ID = 10 ** 9
        self.root = None
        self.values = {}

    def update(self, task_id: int, value: int) -> None:
        # delete old value if exists
        if task_id in self.values:
            old_value = self.values[task_id]
            self.root = self._update(self.root, task_id, -old_value, self.MIN_ID, self.MAX_ID)

        self.values[task_id] = value
        self.root = self._update(self.root, task_id, value, self.MIN_ID, self.MAX_ID)

    def _update(self, node: SegmentTreeNode | None, task_id: int, delta: int, start: int, end: int) -> SegmentTreeNode:
        if node is None:
            node = SegmentTreeNode(start, end)

        node.sum += delta

        # leaf node
        if start == end:
            return node

        mid = (start + end) // 2
        if task_id <= mid:
            node.left_child = self._update(node.left_child, task_id, delta, start, mid)
        else:
            node.right_child = self._update(node.right_child, task_id, delta, mid + 1, end)

        return node

    def delete(self, task_id: int) -> None:
        if task_id not in self.values:
            raise KeyError(self.NON_EXISTING_TASK_ERROR)

        value = self.values[task_id]
        self.root = self._update(self.root, task_id, -value, self.MIN_ID, self.MAX_ID)
        del self.values[task_id]

    def query(self, start_id: int, end_id: int) -> int:
        if start_id > end_id:
            raise ValueError(self.INVALID_RANGE_ERROR)

        if self.root is None:
            return 0

        return self._query(self.root, start_id, end_id)

    def _query(self, node: SegmentTreeNode | None, query_start: int, query_end: int) -> int:
        # no overlap
        if node is None or node.end < query_start or node.start > query_end:
            return 0

        # complete overlap
        if query_start <= node.start and node.end <= query_end:
            return node.sum

        # partial overlap
        left_sum = self._query(node.left_child, query_start, query_end) if node.left_child else 0
        right_sum = self._query(node.right_child, query_start, query_end) if node.right_child else 0

        return left_sum + right_sum

    def __len__(self) -> int:
        return len(self.values)

    def __repr__(self) -> str:
        if self.root is None or self.root.sum == 0:
            return f'SegmentTree(empty)'

        result = f'SegmentTree(tasks = {len(self.values)})\n'
        result += repr(self.root)
        return result
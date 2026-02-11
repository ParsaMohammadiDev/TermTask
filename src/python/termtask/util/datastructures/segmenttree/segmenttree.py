from src.python.termtask.util.datastructures.segmenttree.segmentreenode import SegmentTreeNode

class SegmentTree:
    def __init__(self, min_id : int, max_id : int):
        self.INVALID_RANGE_ERROR = f'task ID out of supported range [{min_id}, {max_id}]'
        self.NON_EXISTING_TASK_ERROR = 'task not found'
        self.INVALID_RANGE_ERROR = 'invalid ID range'
        self.min_id = min_id
        self.max_id = max_id
        self.root = self._build(min_id, max_id)
        self.values = {}

    def _build(self, start: int, end: int) -> SegmentTreeNode:
        node = SegmentTreeNode(start, end)

        # leaf node
        if start == end:
            return node

        mid = (start + end) // 2
        node.left_child = self._build(start, mid)
        node.right_child = self._build(mid + 1, end)
        return node

    def update(self, task_id: int, value: int) -> None:
        if task_id < self.min_id or task_id > self.max_id:
            raise ValueError(self.INVALID_RANGE_ERROR)

        # If updating existing task, remove old value first
        if task_id in self.values:
            old_value = self.values[task_id]
            self._update(self.root, task_id, -old_value)

        # Add new value
        self.values[task_id] = value
        self._update(self.root, task_id, value)

    def _update(self, node: SegmentTreeNode, task_id: int, delta: int) -> None:
        if node is None:
            node = SegmentTreeNode(task_id, delta)

        # Update current node's sum
        node.sum += delta

        # leaf
        if node.start == node.end:
            return

        mid = (node.start + node.end) // 2
        if task_id <= mid:
            self._update(node.left_child, task_id, delta)
        else:
            self._update(node.right_child, task_id, delta)

    def delete(self, task_id: int) -> None:
        if task_id not in self.values:
            raise KeyError(self.NON_EXISTING_TASK_ERROR)

        value = self.values[task_id]
        self._update(self.root, task_id, -value)
        del self.values[task_id]

    def query(self, start_id: int, end_id: int) -> int:
        if start_id > end_id:
            raise ValueError(self.INVALID_RANGE_ERROR)

        start_id = max(self.min_id, start_id)
        end_id = min(self.max_id, end_id)
        return self._query(self.root, start_id, end_id)

    def _query(self, node: SegmentTreeNode, query_start: int, query_end: int) -> int:
        if node is None:
            return 0

        # non-overlapping range
        if node.end < query_start or node.start > query_end:
            return 0

        # complete-overlapping range
        if query_start <= node.start and node.end <= query_end:
            return node.sum

        # partial-overlapping range
        left_sum = self._query(node.left_child, query_start, query_end)
        right_sum = self._query(node.right_child, query_start, query_end)

        return left_sum + right_sum

    def __len__(self) -> int:
        return len(self.values)

    def __repr__(self) -> str:
        if self.root is None or self.root.sum == 0:
            return f'SegmentTree(empty)'

        result = f'SegmentTree(tasks = {len(self.values)})\n'
        result += repr(self.root)
        return result
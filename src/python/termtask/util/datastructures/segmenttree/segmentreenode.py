class SegmentTreeNode:
    def __init__(self, start : int, end : int):
        self.start = start
        self.end = end
        self.sum = 0
        self.right_child : SegmentTreeNode | None = None
        self.left_child : SegmentTreeNode | None= None
from intervaltreenode import IntervalTreeNode

class IntervalTree:
    def __init__(self):
        self.root : IntervalTreeNode | None = None
        self.size = 0
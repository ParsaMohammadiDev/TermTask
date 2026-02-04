class IntervalTreeNode:
    def __init__(self, low : int, high : int, key : any):
        self.low = low
        self.high = high
        self.max : int =  high
        self.key = key
        self.left_child : IntervalTreeNode | None = None
        self.right_child : IntervalTreeNode | None = None
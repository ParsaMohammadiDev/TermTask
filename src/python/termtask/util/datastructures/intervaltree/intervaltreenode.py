class IntervalTreeNode:
    def __init__(self, low : int, high : int, key : any):
        self.low = low
        self.high = high
        self.max : int =  high
        self.key = key
        self.left_child : IntervalTreeNode | None = None
        self.right_child : IntervalTreeNode | None = None

    def update_max(self):
        self.max = self.high
        if self.left_child:
            self.max = max(self.max, self.left_child.max)
        if self.right_child:
            self.max = max(self.max, self.right_child.max)
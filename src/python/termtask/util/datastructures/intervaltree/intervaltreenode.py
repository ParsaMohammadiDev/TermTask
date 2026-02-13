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

    # AI-Generated
    def __repr__(self) -> str:
        def _build_tree_string(node, prefix='', is_left=None):
            if node is None:
                return ''

            node_str = f'[{node.low}, {node.high}] (max = {node.max}) key = {str(node.key)}'
            if is_left is None:
                connector = '└── '
                new_prefix = '    '
            elif is_left:
                connector = '├── '
                new_prefix = prefix + '│   '
            else:
                connector = '└── '
                new_prefix = prefix + '    '

            result = prefix + connector + node_str + '\n'
            has_left = node.left_child is not None
            has_right = node.right_child is not None
            if has_left and has_right:
                result += _build_tree_string(node.left_child, new_prefix, True)
                result += _build_tree_string(node.right_child, new_prefix, False)
            elif has_left:
                result += _build_tree_string(node.left_child, new_prefix, False)
            elif has_right:
                result += _build_tree_string(node.right_child, new_prefix, False)

            return result

        return _build_tree_string(self, '', None).rstrip()
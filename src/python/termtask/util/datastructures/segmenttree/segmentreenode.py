class SegmentTreeNode:
    def __init__(self, start : int, end : int):
        self.start = start
        self.end = end
        self.sum = 0
        self.right_child : SegmentTreeNode | None = None
        self.left_child : SegmentTreeNode | None= None

    # AI-Generated
    def __repr__(self) -> str:
        def _build_tree_string(node, prefix='', is_left=None):
            if node is None or node.sum == 0:
                return ''

            node_str = f'[{node.start}, {node.end}] sum = {node.sum}'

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
            left_has_value = node.left_child and node.left_child.sum != 0
            right_has_value = node.right_child and node.right_child.sum != 0
            if left_has_value and right_has_value:
                result += _build_tree_string(node.left_child, new_prefix, True)
                result += _build_tree_string(node.right_child, new_prefix, False)
            elif left_has_value:
                result += _build_tree_string(node.left_child, new_prefix, False)
            elif right_has_value:
                result += _build_tree_string(node.right_child, new_prefix, False)

            return result

        return _build_tree_string(self, '', None).rstrip()
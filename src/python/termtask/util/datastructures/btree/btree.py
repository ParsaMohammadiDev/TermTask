from typing import Any

from src.python.termtask.util.datastructures.btree.btreenode import BTreeNode

class BTree:
    def __init__(self, order : int):
        self.order = order
        self.root = BTreeNode(order)

    def insert(self, key : any) -> None:
        if self.root.is_full():
            self._split_root()

        self.root.insert_non_full(key)

    def _split_root(self):
        new_root = BTreeNode(self.order, False)
        new_root.children.append(self.root)
        new_root.split_child(0, self.root)
        self.root = new_root

    def search(self, key : any) -> Any | None:
        node, key_index = self.root.search(key)
        return None if node is None else node[key_index]

    def delete(self, key : any) -> None:
        self.root.delete(key)
        if len(self.root) == 0 and not self.root.is_leaf:
            self._shrink_root()

    def _shrink_root(self):
        self.root = self.root.children[0]

    # AI-Generated
    def __repr__(self) -> str:
        if len(self.root) == 0:
            return f'BTree(order = {self.order}, empty)'

        result = f'BTree(order = {self.order})\n'
        result += str(self.root.keys) + '\n'

        if not self.root.is_leaf and self.root.children:
            for i, child in enumerate(self.root.children):
                is_last = (i == len(self.root.children) - 1)
                connector = '└── ' if is_last else '├── '
                prefix = '    ' if is_last else '│   '

                result += connector + str(child.keys) + '\n'

                # Recursively add child's children
                if not child.is_leaf and child.children:
                    result += self._build_subtree(child, prefix)

        return result.rstrip()

    # AI-Generated
    def _build_subtree(self, node, parent_prefix):
        result = ''
        for i, child in enumerate(node.children):
            is_last = (i == len(node.children) - 1)
            connector = '└── ' if is_last else '├── '
            child_prefix = parent_prefix + ('    ' if is_last else '│   ')

            result += parent_prefix + connector + str(child.keys) + '\n'

            if not child.is_leaf and child.children:
                result += self._build_subtree(child, child_prefix)

        return result
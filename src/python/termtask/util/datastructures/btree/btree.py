from btreenode import BTreeNode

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
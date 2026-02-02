from __future__ import annotations

class BTreeNode:
    def __init__(self, order : int, is_leaf = True):
        self.order = order
        self.is_leaf = is_leaf
        self.keys = []
        self.children = []
        self.size = 0

    def search(self, key : any) -> tuple[BTreeNode | None, int]:
        i = 0
        while i < self.size and self.keys[i] < key:
            i += 1

        if i < self.size and key == self.keys[i]:
            return self, i

        if self.is_leaf:
            return None, -1

        return self.children[i].search(key)

    def split_child(self, child_index : int, child : BTreeNode) -> None:
        median_index = child.size // 2
        median = child.keys[median_index]
        new_child = BTreeNode(child.order, child.is_leaf)

        # split keys
        new_child.keys = child.keys[median_index + 1:]
        new_child.size = child.size - median_index - 1
        child.keys = child.keys[:median_index]
        child.size = median_index

        # split children
        if not child.is_leaf:
            new_child.children = child.children[median_index + 1:]
            child.children = child.children[:median_index + 1]

        # push median element upward
        self.keys.insert(child_index, median)
        self.size += 1
        self.children.insert(child_index + 1, new_child)

    def insert_non_full(self, key : any) -> None:
        if self.is_leaf:
            self._insert_key(key)
        else:
            self._insert_key_in_children(key)

    def _insert_key(self, key : any) -> None:
        self.keys.append(key)
        j = self.size
        self.size += 1
        while j > 0 and self.keys[j] < self.keys[j - 1]:
            self.keys[j], self.keys[j - 1] = self.keys[j - 1], self.keys[j]
            j -= 1

    def _find_insert_index(self, key : any) -> int:
        j = self.size - 1
        while j > -1 and key < self.keys[j]:
            j -= 1

        j += 1
        return j

    def _insert_key_in_children(self, key : any) -> None:
        j = self._find_insert_index(key)
        insert_child = self.children[j]
        if insert_child.is_full():
            self.split_child(j, insert_child)
            if key > self.keys[j]:
                j += 1
                insert_child = self.children[j]

        insert_child.insert_non_full(key)

    def is_full(self) -> bool:
        return self.size == 2 * self.order - 1

    def __getitem__(self, item):
        if item < 0 or item >= self.size:
            raise IndexError

        return self.keys[item]
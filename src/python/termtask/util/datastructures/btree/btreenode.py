from __future__ import annotations

class BTreeNode:
    def __init__(self, order : int, is_leaf = True):
        self.order = order
        self.is_leaf = is_leaf
        self.keys = []
        self.children = []
        self.size = 0

    def insert_non_full(self, key : any) -> None:
        if self.is_leaf:
            self._insert_key(key)
        else:
            self._insert_key_in_children(key)

    def _insert_key(self, key: any) -> None:
        j = self.size
        while j > 0 and key < self.keys[j - 1]:
            j -= 1

        if j < self.size and key == self.keys[j]:
            raise ValueError('key already exists')

        if j > 0 and key == self.keys[j - 1]:
            raise ValueError('key already exists')

        self.keys.insert(j, key)
        self.size += 1

    def _insert_key_in_children(self, key : any) -> None:
        j = self._find_insert_index(key)
        insert_child = self.children[j]
        if insert_child.is_full():
            self.split_child(j, insert_child)
            if key == self.keys[j]:
                raise ValueError('key already exists')

            if key > self.keys[j]:
                j += 1
                insert_child = self.children[j]

        insert_child.insert_non_full(key)

    def _find_insert_index(self, key : any) -> int:
        j = self.size - 1
        while j > -1 and key < self.keys[j]:
            j -= 1

        j += 1
        return j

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

    def search(self, key : any) -> tuple[BTreeNode | None, int]:
        i = self._find_key_index(key)

        if i < self.size and key == self.keys[i]:
            return self, i

        # key not found
        if self.is_leaf:
            return None, -1

        return self.children[i].search(key)

    def _find_key_index(self, key : any) -> int:
        i = 0
        while i < self.size and self.keys[i] < key:
            i += 1

        return i

    def delete(self, key : any) -> None:
        i = self._find_key_index(key)

        if i < self.size and key == self.keys[i]:
            self._delete_key(i)
            return

        # key not found
        if self.is_leaf:
            raise KeyError(key)

        self.children[i].delete(key)
        if self.children[i]._is_min_keys_violated():
            self._rebalance(i)

    def _delete_key(self, key_index : int) -> None:
        if self.is_leaf:
            self._delete_from_leaf(key_index)
        else:
            self._delete_from_internal(key_index)

    def _delete_from_leaf(self, key_index : int) -> None:
        self.keys.pop(key_index)
        self.size -= 1

    def _delete_from_internal(self, key_index : int) -> None:
        # replace with successor
        successor_node = self._find_successor_node(key_index)
        self.keys[key_index] = successor_node.keys[0]
        self.children[key_index + 1].delete(successor_node.keys[0])
        if self.children[key_index + 1]._is_min_keys_violated():
            self._rebalance(key_index + 1)

    def _find_successor_node(self, key_index : int) -> BTreeNode:
        subtree = self.children[key_index + 1]
        while not subtree.is_leaf:
            subtree = subtree.children[0]

        return subtree

    def _rebalance(self, child_index : int):
        has_left_child = child_index > 0
        has_right_child = child_index < self.size
        if has_left_child and self.children[child_index - 1]._can_lend_key():
            self._borrow_from_left_sibling(child_index)
        elif has_right_child and self.children[child_index + 1]._can_lend_key():
            self._borrow_from_right_sibling(child_index)
        else:
            self._merge(child_index)

    def _merge(self, child_index : int) -> None:
        # merge with left sibling if possible else with right sibling
        if child_index > 0:
            left_index = child_index - 1
            right_index = child_index
        else:
            left_index = child_index
            right_index = child_index + 1

        left_child = self.children[left_index]
        right_child = self.children[right_index]
        parent_key = self.keys[left_index]

        left_child.keys.append(parent_key)
        left_child.keys.extend(right_child.keys)
        left_child.children.extend(right_child.children)
        left_child.size = len(left_child.keys)

        self.keys.pop(left_index)
        self.children.pop(right_index)
        self.size -= 1

    def _borrow_from_left_sibling(self, child_index : int) -> None:
        child = self.children[child_index]
        left_sibling = self.children[child_index - 1]

        child.keys.insert(0, self.keys[child_index -1])
        child.size += 1

        self.keys[child_index - 1] = left_sibling.keys.pop()
        left_sibling.size -= 1

        if not child.is_leaf:
            child.children.insert(0, left_sibling.children.pop())

    def _borrow_from_right_sibling(self, child_index : int) -> None:
        child = self.children[child_index]
        right_sibling = self.children[child_index + 1]

        child.keys.append(self.keys[child_index])
        child.size += 1

        self.keys[child_index] = right_sibling.keys.pop(0)
        right_sibling.size -= 1

        if not child.is_leaf:
            child.children.append(right_sibling.children.pop(0))

    def _is_min_keys_violated(self):
        return self.size < self.order - 1

    def _can_lend_key(self):
        return self.size > self.order - 1

    def is_full(self) -> bool:
        return self.size == 2 * self.order - 1

    def __len__(self) -> int:
        return self.size

    def __getitem__(self, item):
        if item < 0 or item >= self.size:
            raise IndexError

        return self.keys[item]

    def __repr__(self) -> str:
        def _build_tree_string(node, prefix="", is_last = True):
            keys_str = str(node.keys)
            connector = "└── " if is_last else "├── "
            result = prefix + connector + keys_str + "\n"

            if not node.is_leaf and node.children:
                # Determine the prefix for children
                child_prefix = prefix + ("    " if is_last else "│   ")

                for i, child in enumerate(node.children):
                    is_last_child = (i == len(node.children) - 1)
                    result += _build_tree_string(child, child_prefix, is_last_child)

            return result

        return _build_tree_string(self, "", True).rstrip()
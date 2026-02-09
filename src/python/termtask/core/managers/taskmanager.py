from src.python.termtask.util.datastructures.btree.btree import BTree

class TaskManager:
    def __init__(self):
        self.BTREE_ORDER = 2
        self.tasks = BTree(2)
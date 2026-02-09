from src.python.termtask.core.managers.intervalmanager import IntervalManager
from src.python.termtask.core.task import Task
from src.python.termtask.util.datastructures.btree.btree import BTree

class TaskManager:
    def __init__(self):
        self.BTREE_ORDER = 2
        self.tasks = BTree(2)
        self.interval_manager = IntervalManager()

    def insert_task(self, task : Task):
        self.tasks.insert(task)
        self.interval_manager.insert_task(task)
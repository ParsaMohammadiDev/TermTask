from src.python.termtask.core.managers.intervalmanager import IntervalManager
from src.python.termtask.core.task.task import Task
from src.python.termtask.core.task.taskfactory import TaskFactory
from src.python.termtask.util.datastructures.btree.btree import BTree

class TaskManager:
    def __init__(self):
        self.BTREE_ORDER = 2
        self.tasks = BTree(2)
        self.interval_manager = IntervalManager()
        self.task_factory = TaskFactory()

    def insert_task(self, task :Task):
        self.tasks.insert(task)
        self.interval_manager.insert_task(task)

    def delete_task(self, task_id : int):
        key_task = self.tasks.search(self.task_factory.make_task(task_id))
        self.tasks.delete(key_task)
        self.interval_manager.delete_task(task_id)
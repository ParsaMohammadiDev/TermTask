from src.python.termtask.core.task import Task
from src.python.termtask.util.datastructures.intervaltree.intervaltree import IntervalTree

class IntervalManager:
    def __init__(self):
        self.task_intervals = IntervalTree()

    def insert_task(self, task : Task):
        self.task_intervals.insert(task.start_time, task.end_time, task.task_id)

    def delete_task(self, task : Task):
        self.task_intervals.delete(task.start_time, task.end_time)
from src.python.termtask.core.task.task import Task
from src.python.termtask.util.datastructures.intervaltree.intervaltree import IntervalTree

class IntervalManager:
    def __init__(self):
        self.task_intervals = IntervalTree()

    def insert_task(self, task : Task):
        self.task_intervals.insert(task.start_time, task.end_time, task.task_id)

    def delete_task(self, task : Task):
        self.task_intervals.delete(task.start_time, task.end_time)

    def get_overlaps(self, start_time : int, end_time : int) -> list[tuple[int, int, any]]:
        return self.task_intervals.find_overlaps(start_time, end_time)

    def get_tree_string_repr(self):
        return str(self.task_intervals)
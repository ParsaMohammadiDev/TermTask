from src.python.termtask.core.managers.intervalmanager import IntervalManager
from src.python.termtask.core.task.insertrequest import InsertRequest
from src.python.termtask.core.task.task import Task
from src.python.termtask.core.task.taskfactory import TaskFactory
from src.python.termtask.util.datastructures.btree.btree import BTree
from src.python.termtask.util.datastructures.segmenttree.segmenttree import SegmentTree

class TaskManager:
    def __init__(self):
        self.KEY_ERROR = 'task not found'
        self.EXISTING_TASK_ERROR = 'task already exists'
        self.BTREE_ORDER = 2
        self.MIN_ID = -10_000
        self.MAX_ID = 10_000
        self.tasks = BTree(2)
        self.interval_manager = IntervalManager()
        self.range_sums = SegmentTree(self.MIN_ID, self.MAX_ID)

    def insert_task(self, task :Task) -> InsertRequest:
        overlaps_list = self.interval_manager.get_overlaps(task.start_time, task.end_time)
        request = InsertRequest(task.task_id, overlaps_list)
        if request.has_overlap():
            return request

        try:
            self.tasks.insert(task)
        except ValueError:
            raise ValueError(self.EXISTING_TASK_ERROR)

        self.interval_manager.insert_task(task)
        self.range_sums.update(task.task_id, task.value)
        return request

    def delete_task(self, task_id : int) -> None:
        key_task = self.tasks.search(TaskFactory.make_task(task_id))
        if not key_task:
            raise ValueError(self.KEY_ERROR)

        self.tasks.delete(key_task)
        self.interval_manager.delete_task(key_task)
        self.range_sums.delete(task_id)

    def update_task(self, new_task : Task) -> InsertRequest:
        key_task = self.tasks.search(new_task)
        if not key_task:
            raise ValueError(self.KEY_ERROR)

        self.interval_manager.delete_task(key_task)
        request = self._make_insert_request(key_task.task_id, new_task.start_time, new_task.end_time)
        if request.has_overlap():
            return request

        # update data
        key_task.start_time = new_task.start_time
        key_task.end_time = new_task.end_time
        key_task.value = new_task.value
        self.range_sums.update(key_task.task_id, new_task.value)

        # reinsert in intervals
        self.interval_manager.insert_task(new_task)
        return request

    def query_task_id(self, task_id : int) -> Task:
        key_task = TaskFactory.make_task(task_id)
        task = self.tasks.search(key_task)
        if not task:
            raise ValueError(self.KEY_ERROR)

        return task

    def query_task_sum(self, start_id : int, end_id : int) -> int:
        return self.range_sums.query(start_id, end_id)

    def _make_insert_request(self, task_id : int, start_time : int, end_time : int) -> InsertRequest:
        overlaps_list = self.interval_manager.get_overlaps(start_time, end_time)
        return InsertRequest(task_id, overlaps_list)

    def get_tree_string_repr(self) -> str:
        string = str(self.tasks)
        string += f'\n\n{self.interval_manager.get_tree_string_repr()}'
        string += f'\n\n{str(self.range_sums)}'
        return string
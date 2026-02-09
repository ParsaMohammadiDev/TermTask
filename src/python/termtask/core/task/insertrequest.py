from src.python.termtask.core.task.task import Task

class InsertRequest:
    def __init__(self, task_id : int, overlap_list : list[tuple[int, int, any]]):
        self.task_id = task_id
        self.overlap_list = overlap_list

    def has_overlap(self):
        return len(self.overlap_list) > 0
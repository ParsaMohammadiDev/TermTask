from src.python.termtask.core.task.task import Task

class TaskFactory:
    @staticmethod
    def make_task(task_id : int, start_time : int = 0, end_time : int = 0, value : int = 0) -> Task:
        return Task(task_id, start_time, end_time, value)
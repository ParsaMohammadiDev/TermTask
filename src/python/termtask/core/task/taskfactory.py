from src.python.termtask.core.task.task import Task

class TaskFactory:
    @staticmethod
    def make_task(task_id : int, start_time : int, end_time : int, value : int) -> Task:
        return Task(task_id, start_time, end_time, value)

    @staticmethod
    def make_task(task_id : int):
        return Task(task_id, 0, 0, 0)
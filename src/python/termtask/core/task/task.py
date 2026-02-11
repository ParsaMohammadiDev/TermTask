from functools import total_ordering

@total_ordering
class Task:
    def __init__(self, task_id : int, start_time : int, end_time : int, value : int):
        self.task_id = task_id
        self.start_time = start_time
        self.end_time = end_time
        self.value = value

    def update(self, start_time : int, end_time : int, value : int):
        self.start_time = start_time
        self.end_time = end_time
        self.value = value

    def __str__(self):
        string = ''
        string += f'Task id : {self.task_id}'
        string += f'\nInterval : [{self.start_time}, {self.end_time}]'
        string += f'\nValue : {self.value}'
        return string

    def __repr__(self):
        return str(self.task_id)

    def __eq__(self, other):
        return self.task_id == other.task_id

    def __lt__(self, other):
        return self.task_id < other.task_id
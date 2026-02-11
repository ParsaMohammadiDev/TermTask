from abc import ABC, abstractmethod
from src.python.termtask.app.shell import TermTaskShell
from src.python.termtask.core.managers.taskmanager import TaskManager
from src.python.termtask.core.task.taskfactory import TaskFactory

class Command(ABC):
    @abstractmethod
    def set_args(self, args : tuple):
        pass

    @abstractmethod
    def execute(self):
        pass

class Exit(Command):
    def set_args(self, args : tuple):
        pass

    def execute(self):
        exit(0)

class InsertTask(Command):
    def __init__(self, task_manager : TaskManager, shell : TermTaskShell):
        self.task_manager = task_manager
        self.shell = shell
        self.task_id = None
        self.start_time = None
        self.end_time = None
        self.value = None

    def set_args(self, args : tuple):
        self.task_id = args[0]
        self.start_time = args[1]
        self.end_time = args[2]
        self.value = args[3]

    def execute(self):
        task = TaskFactory.make_task(self.task_id, self.start_time, self.end_time, self.value)
        request = self.task_manager.insert_task(task)
        if request.has_overlap():
            self.shell.print_overlaps(request)

class UpdateTask(Command):
    def __init__(self, task_manager : TaskManager, shell : TermTaskShell):
        self.task_manager = task_manager
        self.shell = shell
        self.task_id = None
        self.start_time = None
        self.end_time = None
        self.value = None

    def set_args(self, args: tuple):
        self.task_id = args[0]
        self.start_time = args[1]
        self.end_time = args[2]
        self.value = args[3]

    def execute(self):
        new_task = TaskFactory.make_task(self.task_id, self.start_time, self.end_time, self.value)
        request = self.task_manager.update_task(new_task)
        if request.has_overlap():
            self.shell.print_overlaps(request)

class DeleteTask(Command):
    def __init__(self, task_manager : TaskManager):
        self.task_manager = task_manager
        self.task_id = None

    def set_args(self, args: list):
        self.task_id = args[0]

    def execute(self):
        self.task_manager.delete_task(self.task_id)

class QueryTaskID(Command):
    def __init__(self, task_manager : TaskManager, shell : TermTaskShell):
        self.task_manager = task_manager
        self.shell = shell
        self.task_id = None

    def set_args(self, args: tuple):
        self.task_id = args[0]

    def execute(self):
        task = self.task_manager.query_task_id(self.task_id)
        self.shell.print_task(task)

class QueryTaskSum(Command):
    def __init__(self, task_manager : TaskManager, shell : TermTaskShell):
        self.task_manager = task_manager
        self.shell = shell
        self.end_id = None
        self.start_id = None

    def set_args(self, args: tuple):
        self.start_id = args[0]
        self.end_id = args[1]

    def execute(self):
        result = self.task_manager.query_task_sum(self.start_id, self.end_id)
        self.shell.print_message(str(result))

class PrintTrees(Command):
    def __init__(self, task_manager : TaskManager, shell : TermTaskShell):
        self.task_manager = task_manager
        self.shell = shell

    def set_args(self, args: tuple):
        pass

    def execute(self):
        self.shell.print_message(self.task_manager.get_tree_string_repr())
from src.python.termtask.app.command.parser import CommandParser
from src.python.termtask.app.shell import TermTaskShell
from src.python.termtask.core.managers.taskmanager import TaskManager

class TermTask:
    def __init__(self):
        self.VERSION = '1.0'

        self.task_manager = TaskManager()
        self.shell = TermTaskShell(self.VERSION)
        self.parser = CommandParser(self.task_manager, self.shell)

    def run(self):
        self.shell.print_intro()
        while True:
            try:
                command_tokens = self.shell.read_command()
                command = self.parser.parse_command(command_tokens)
                command.execute()
            except ValueError as error:
                self.shell.print_error(str(error))

if __name__ == '__main__':
    app = TermTask()
    app.run()
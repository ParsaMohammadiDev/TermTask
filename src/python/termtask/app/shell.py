import shlex
from src.python.termtask.core.task.insertrequest import InsertRequest

class TermTaskShell:
    def __init__(self, version : str):
        self.PROMPT_MESSAGE = "\n⟩ "
        self.CLEAR_CONSOLE = '\033[2J\033[H'
        self.COLORS = {
            'RED' : '\033[31m',
            'BLUE' : '\033[94m',
            'YELLOW' : '\033[38;5;230m',
            'RESET' : '\033[0m'
        }
        self.VERSION = version

    def print_intro(self):
        self._clear_console()
        self.print_message(f'{self.COLORS['BLUE']}TermTask{self.COLORS["RESET"]}')
        self.print_message(f'version {self.VERSION}', new_line = False)

    def print_task(self, task):
        self.print_message('\nTask Information :')
        self.print_message(str(task), new_line = False)

    def print_overlaps(self, insert_request : InsertRequest):
        task_id = insert_request.task_id
        self.print_error('Overlaps detected :')
        for overlap in insert_request.overlap_list:
            overlap_id = overlap[2]
            self.print_error(f'conflict between <{task_id}> and <{overlap_id}>', new_line = False)

    def print_message(self, message : str, new_line = True):
        print(f'{'\n' if new_line else ''}{self.COLORS['YELLOW']}{message}{self.COLORS["RESET"]}')

    def read_command(self) -> list[str]:
        command_string = self._read_line()
        return shlex.split(command_string)

    def print_error(self, error_message : str, new_line = True):
        print(f'{'\n' if new_line else ''}{self.COLORS['RED']}{error_message}{self.COLORS["RESET"]}')

    def _read_line(self) -> str:
        return input(self.PROMPT_MESSAGE)

    def _clear_console(self):
        print(self.CLEAR_CONSOLE)
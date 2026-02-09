from typing import Callable

from src.python.termtask.app.command.commands import Exit, InsertTask, Command
from src.python.termtask.app.shell import TermTaskShell
from src.python.termtask.core.managers.taskmanager import TaskManager

class CommandParser:
    def __init__(self, task_manager : TaskManager, shell : TermTaskShell):
        self.COMMANDS : dict[str, Command] = {
            'exit' : Exit(),
            'insert' : InsertTask(task_manager, shell)
        }
        self.PARSERS : dict[str, Callable] = {
            'exit' : None,
            'insert' : self._parse_insert_update_tokens
        }

    def parse_command(self, tokens : list[str]) -> Command:
        try:
            command_string = tokens[0].lower()
        except IndexError:
            raise ValueError('Invalid command')

        if command_string not in self.COMMANDS:
            raise ValueError('Invalid command')

        command = self.COMMANDS[command_string]
        parser = self.PARSERS[command_string]
        if parser:
            command.set_args(parser(tokens[1:]))

        return command

    def _parse_insert_update_tokens(self, tokens : list[str]) -> tuple:
        try:
            task_id = int(tokens[0])
            start_time = int(tokens[1])
            end_time = int(tokens[2])
            value = int(tokens[3])
        except ValueError:
            raise ValueError('arguments must be integers')
        except IndexError:
            raise ValueError('invalid arguments')

        return task_id, start_time, end_time, value
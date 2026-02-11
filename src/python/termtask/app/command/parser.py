from typing import Callable
from src.python.termtask.app.command.commands import Exit, InsertTask, Command, DeleteTask, UpdateTask, QueryTaskID, \
    QueryTaskSum, PrintTrees
from src.python.termtask.app.shell import TermTaskShell
from src.python.termtask.core.managers.taskmanager import TaskManager

class CommandParser:
    def __init__(self, task_manager : TaskManager, shell : TermTaskShell):
        self.COMMANDS : dict[str, Command] = {
            'exit' : Exit(),
            'inserttask' : InsertTask(task_manager, shell),
            'deletetask' : DeleteTask(task_manager),
            'updatetask' : UpdateTask(task_manager, shell),
            'querytaskid' : QueryTaskID(task_manager, shell),
            'querytasksum' : QueryTaskSum(task_manager, shell),
            'printtrees' : PrintTrees(task_manager, shell),
        }
        self.PARSERS : dict[str, Callable] = {
            'exit' : None,
            'inserttask' : self._parse_task_data,
            'deletetask' : self._parse_task_id,
            'updatetask' : self._parse_task_data,
            'querytaskid' : self._parse_task_id,
            'querytasksum' : self._parse_id_ranges,
            'printtrees' : None
        }
        self.ARGUMENT_ERROR = 'invalid arguments'
        self.CAST_ERROR = 'arguments must be integers'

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

    def _parse_task_data(self, tokens : list[str]) -> list:
        try:
            task_id = int(tokens[0])
            start_time = int(tokens[1])
            end_time = int(tokens[2])
            value = int(tokens[3])
        except ValueError:
            raise ValueError(self.CAST_ERROR)
        except IndexError:
            raise ValueError(self.ARGUMENT_ERROR)

        return [task_id, start_time, end_time, value]
    
    def _parse_task_id(self, tokens : list[str]) -> list:
        try:
            task_id = int(tokens[0])
        except ValueError:
            raise ValueError(self.CAST_ERROR)
        except IndexError:
            raise ValueError(self.ARGUMENT_ERROR)

        return [task_id]

    def _parse_id_ranges(self, tokens : list[str]) -> list:
        try:
            start_id = int(tokens[0])
            end_id = int(tokens[1])
        except ValueError:
            raise ValueError(self.CAST_ERROR)
        except IndexError:
            raise ValueError(self.ARGUMENT_ERROR)

        return [start_id, end_id]
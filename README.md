# **TermTask**
###### Terminal Task Manager
___
## Project description
**TermTask** is a terminal task manager specifically designed to demonstrate use cases of **B-Tree**, 
**Interval Tree**, and **Segment Tree** in efficiently storing data on block-based storage and 
applying fast range and interval queries. Consequently, TermTask is considered a 
DSA (Data Structures and Algorithms) project.
___
## Shell and Interface
TermTask provides a command-line shell that supports Unix-like commands via the `shlex` module.
The following table shows the commands supported by TermTask:

| Command                                                                        | operation                                                        | Output                                                 |
|--------------------------------------------------------------------------------|------------------------------------------------------------------|--------------------------------------------------------|
| `InsertTask <task_id : int> <start_time : int> <end_time : int> <value : int>` | Inserts a new task with given data if no overlapping tasks exist. | List of overlapping task IDs, if any                   |
| `UpdateTask <task_id : int> <start_time : int> <end_time : int> <value : int>` | Updates an existing task with the given ID                       | List of overlapping task IDs with updated task, if any |
| `DeleteTask <task_id : int>`                                                   | Deletes an existing task with the given ID                       | -                                                      |
| `QueryTaskID <task_id : int>`                                                  | Finds the task with given ID value                               | Task information                                       |
| `QueryTaskSum <task_id : int> <task_id : int>`                                 | Calculates sum of all task values for IDs in the given range     | Summation of task values in the given ID range         |
| `PrintTrees`                                                                   | Prints the tree structure of the all internal trees              | Tree structures                                        |
| `Exit`                                                                         | Completely closes the program without saving data                | -                                                      |
___
## Notes

- TermTask currently supports integer ID values for tasks in the range [-10⁹, 10⁹]
- TermTask features comprehensive exception handling with color-coded UI feedback.
- More technical guide is available in the [TermTask Data Structures Documentation](asserts/TermTask_DS_doc.pdf).
___
Parsa Mohammadi

KNTU - 2026
Markdown
# Task Manager (CLI)

A simple command-line task manager written in Python that stores tasks locally in a `tasks.json` file.

## Features

- Add new tasks without duplicates
- View a numbered list of saved tasks
- Delete tasks by their number
- Persist data between runs in `tasks.json`

## Requirements

- Python 3.x (uses only the built-in `json` module)

## Usage

Run the script from the terminal:

```bash
python main.py



1. Add task
2. Show tasks
3. Delete task
0. Exit
Choice: 1
Enter task: Buy milk

Choice: 1
Enter task: Solve LeetCode 700

Choice: 2
1. Buy milk
2. Solve LeetCode 700

Choice: 3
Enter task number to delete: 1

Choice: 2
1. Solve LeetCode 700

Choice: 0

# To-Do List

A simple command-line To-Do list program written in Python that saves your tasks in a JSON file. It shows a menu in the CLI and you type options ranging from 1-4 to choose.

## Features

- **Add task**: Adds a new task with a task number that increments automatically.
- **Clear task**: Clears the task with the task number and reorders them using `reOrder()`.
- **Display task**: Displays the task with its key and its name.
- **Save & Load**: Saves tasks to a `tasks.json` file with an indent of 4. Handles the creation of the file if it is missing or if it is a first time launch.
- **Exit**: Triggers when the program is getting closed to save the tasks one last time.

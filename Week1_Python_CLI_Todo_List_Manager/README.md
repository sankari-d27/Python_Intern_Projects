
# Python CLI To-Do List Manager

## 1. Project Overview

The Python CLI To-Do List Manager is a simple command-line application that allows users to organize daily activities.

Users can add, view, complete, and remove tasks through an interactive menu.

## 2. Features

- Add new tasks.
- Display all tasks.
- Mark tasks as completed.
- Delete tasks by ID.
- Automatically save tasks in JSON format.
- Validate user input.
- Handle unexpected errors.

## 3. Technologies Used

- Python 3.8 or higher
- JSON for data storage
- Object-Oriented Programming
- unittest for testing

No external dependencies are required.

## 4. Project Structure

```text
todo_list_manager/
│
├── main.py
├── task.py
├── task_manager.py
├── storage.py
├── test_task_manager.py
├── README.md
└── tasks.json (created automatically)
```

## 5. Installation

1. Install Python 3.8 or higher.
2. Download or extract the project.
3. Open a terminal in the project directory.
4. No additional packages are required.

Check Python installation:

```bash
python --version
```

## 6. How to Run

Execute:

```bash
python main.py
```

The application will display an interactive menu.

## 7. Application Menu

```text
========== TO-DO LIST MANAGER ==========

1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Remove Task
5. Exit

========================================
```

Select an option by entering its corresponding number.

## 8. Design Decisions

### Task Class

Represents an individual task and stores its ID, title, and completion status.

### TaskManager Class

Responsible for the main business logic, including adding, viewing, completing, and removing tasks.

### Storage Class

Separates file-handling responsibilities from task management. JSON is used because it is lightweight and supported by Python.

### Main Module

Provides the command-line interface and handles user interaction.

This modular approach makes the application easier to maintain, test, and extend.

## 9. Application Logic

```text
          START
            |
            v
      Load saved tasks
            |
            v
       Display Menu
            |
            v
      Get User Choice
            |
     +------+------+------+
     |      |      |      |
    Add    View  Complete Remove
     |      |      |      |
     +------+------+------+
            |
            v
       Save Changes
            |
            v
      Display Menu
            |
        Exit?
        /   \
       No   Yes
       |     |
       v     v
     Menu   END
```

## 10. Error Handling

The application handles:

- Empty task descriptions.
- Invalid menu selections.
- Non-numeric task IDs.
- Non-existent task IDs.
- Invalid or corrupted JSON data.
- File access errors.
- Keyboard interruption.

## 11. Testing Instructions

Run the unit tests:

```bash
python -m unittest -v
```

Suggested manual test scenarios:

| Test | Expected Result |
|---|---|
| Add a new task | Task added |
| View tasks | Tasks displayed |
| Complete a task | Status becomes Completed |
| Remove a task | Task deleted |
| Enter invalid menu choice | Error message |
| Enter an invalid task ID | Validation message |
| Restart application | Previous tasks retained |
| Add an empty task | Rejected |

## 12. Future Improvements

- Add task priorities.
- Add due dates.
- Search tasks.
- Filter completed and pending tasks.
- Add task editing functionality.
- Introduce a graphical user interface.

## 13. Conclusion

This project demonstrates fundamental Python programming concepts, including classes, functions, modular programming, file handling, exception handling, and unit testing.

The application provides a simple and maintainable solution for managing everyday tasks.

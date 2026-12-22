from task_manager import TaskManager


def display_menu():
    """Display the application menu."""
    print("\n========== TO-DO LIST MANAGER ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Remove Task")
    print("5. Exit")
    print("========================================")


def get_task_id():
    """Get and validate a task ID from the user."""
    try:
        task_id = int(input("Enter Task ID: "))

        if task_id <= 0:
            print("Please enter a positive task ID.")
            return None

        return task_id

    except ValueError:
        print("Invalid input! Please enter a numeric ID.")
        return None


def main():
    """Run the To-Do List Manager application."""
    manager = TaskManager()

    print("\nWelcome to the Python To-Do List Manager!")

    while True:
        display_menu()

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            title = input("Enter task description: ")
            manager.add_task(title)

        elif choice == "2":
            manager.view_tasks()

        elif choice == "3":
            task_id = get_task_id()

            if task_id is not None:
                manager.complete_task(task_id)

        elif choice == "4":
            task_id = get_task_id()

            if task_id is not None:
                manager.remove_task(task_id)

        elif choice == "5":
            print("Thank you for using the To-Do List Manager!")
            break

        else:
            print("Invalid choice! Please select between 1 and 5.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nApplication closed safely.")
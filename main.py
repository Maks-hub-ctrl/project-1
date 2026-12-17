import json
from pathlib import Path

TASKS_FILE = Path("tasks.json")


def load_tasks() -> list[str]:
    """Load tasks from the JSON file."""
    if not TASKS_FILE.exists():
        return []
    try:
        with TASKS_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks: list[str]) -> None:
    """Save tasks to the JSON file."""
    with TASKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)


def add_task() -> None:
    """Add a new unique task."""
    task = input("Enter a new task: ").strip()
    if not task:
        print("Task cannot be empty.")
        return

    tasks = load_tasks()
    if task in tasks:
        print("This task already exists.")
        return

    tasks.append(task)
    save_tasks(tasks)
    print(f"Added: {task}")


def show_tasks() -> list[str]:
    """Display all saved tasks and return the list."""
    tasks = load_tasks()
    if not tasks:
        print("Your task list is empty.")
        return tasks

    print("\nYour tasks:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")
    return tasks


def delete_task() -> None:
    """Delete a task by its number."""
    tasks = show_tasks()
    if not tasks:
        return

    raw_input = input("\nEnter the task number to delete: ").strip()
    if not raw_input.isdigit():
        print("Please enter a valid number.")
        return

    index = int(raw_input)
    if not (1 <= index <= len(tasks)):
        print("Task number out of range.")
        return

    removed = tasks.pop(index - 1)
    save_tasks(tasks)
    print(f"Deleted: {removed}")


def main() -> None:
    """Run the interactive menu loop."""
    while True:
        print("\n--- Task Manager ---")
        print("1. Add task")
        print("2. Show tasks")
        print("3. Delete task")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            show_tasks()
        elif choice == "3":
            delete_task()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()

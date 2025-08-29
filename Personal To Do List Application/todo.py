import json
import os

# Task class
class Task:
    def __init__(self, title, description, category, completed=False):
        self.title = title
        self.description = description
        self.category = category
        self.completed = completed

    def mark_completed(self):
        self.completed = True

# Save tasks to JSON
def save_tasks(tasks, filename="tasks.json"):
    with open(filename, "w") as f:
        json.dump([task.__dict__ for task in tasks], f, indent=4)

# Load tasks from JSON
def load_tasks(filename="tasks.json"):
    if not os.path.exists(filename):
        return []
    with open(filename, "r") as f:
        data = json.load(f)
        return [Task(**task) for task in data]

# Display tasks
def display_tasks(tasks):
    if not tasks:
        print("\nNo tasks found!\n")
        return
    print("\nYour Tasks:")
    for i, task in enumerate(tasks, 1):
        status = "✔ Completed" if task.completed else "✘ Pending"
        print(f"{i}. {task.title} [{task.category}] - {status}")
        print(f"   Description: {task.description}")
    print()

# Main menu
def main():
    tasks = load_tasks()

    while True:
        print("\n--- Personal To-Do List ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            category = input("Enter category (Work/Personal/Urgent): ")
            tasks.append(Task(title, description, category))
            print("✅ Task added successfully!\n")

        elif choice == "2":
            display_tasks(tasks)

        elif choice == "3":
            display_tasks(tasks)
            try:
                num = int(input("Enter task number to mark completed: "))
                tasks[num - 1].mark_completed()
                print("✅ Task marked as completed!\n")
            except (ValueError, IndexError):
                print("⚠ Invalid task number.\n")

        elif choice == "4":
            display_tasks(tasks)
            try:
                num = int(input("Enter task number to delete: "))
                deleted = tasks.pop(num - 1)
                print(f"🗑 Task '{deleted.title}' deleted!\n")
            except (ValueError, IndexError):
                print("⚠ Invalid task number.\n")

        elif choice == "5":
            save_tasks(tasks)
            print("💾 Tasks saved. Exiting program...")
            break

        else:
            print("⚠ Invalid choice, please try again.")

if __name__ == "__main__":
    main()

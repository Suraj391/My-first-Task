# Simple To-Do List Application (Command-Line)
tasks = []

def show_tasks():
    if not tasks:
        print("\nNo tasks yet! Add one.\n")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, start=1):
            status = "✔" if task['done'] else "✗"
            print(f"{i}. {task['title']} [{status}]")

def add_task():
    title = input("Enter task: ")
    tasks.append({"title": title, "done": False})
    print("Task added successfully!")

def mark_done():
    show_tasks()
    try:
        num = int(input("Enter task number to mark as done: "))
        tasks[num-1]["done"] = True
        print("Task marked as done!")
    except (IndexError, ValueError):
        print("Invalid input!")

def delete_task():
    show_tasks()
    try:
        num = int(input("Enter task number to delete: "))
        tasks.pop(num-1)
        print("Task deleted!")
    except (IndexError, ValueError):
        print("Invalid input!")

def main():
    while True:
        print("\n--- To-Do List Menu ---")
        print("1. View tasks")
        print("2. Add task")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Choose an option: ")
        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            mark_done()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()

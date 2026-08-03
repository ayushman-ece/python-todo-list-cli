FILE_NAME = "tasks.txt"


def add_task():
    task = input("Enter a new task: ").strip()

    if not task:
        print("\n❌ Task cannot be empty.\n")
        return

    with open(FILE_NAME, "a") as file:
        file.write(task + "\n")

    print("\n✅ Task added successfully!\n")


def view_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            tasks = file.readlines()

        if not tasks:
            print("\n❌ No tasks found.\n")
            return

        print("\n===== Your Tasks =====")

        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task.strip()}")

        print()

    except FileNotFoundError:
        print("\n❌ No tasks found.\n")


def show_menu():
    print("=" * 30)
    print("📝 TO-DO LIST")
    print("=" * 30)
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")


while True:
    show_menu()

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        print("\n👋 Goodbye!")
        break

    else:
        print("\n❌ Invalid choice. Try again.\n")
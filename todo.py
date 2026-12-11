
def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            return [line.strip() for line in file]
    except FileNotFoundError:
        return []


def save_tasks():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")


tasks = load_tasks()


def add_task():
    task = input("Enter your task: ")
    tasks.append(task)
    save_tasks()
    print("Task added successfully!")


def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


def remove_task():
    view_tasks()

    if tasks:
        try:
            task_no = int(input("Enter task number to remove: "))

            if 1 <= task_no <= len(tasks):
                removed = tasks.pop(task_no - 1)
                save_tasks()
                print(f"Removed: {removed}")
            else:
                print("Invalid task number.")

        except ValueError:
            print("Please enter a valid number.")


while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Tasks")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")

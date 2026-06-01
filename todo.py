TASKS_FILE = "tasks.txt"
tasks = []
def load_tasks():
    try:
        with open(TASKS_FILE, "r") as file:
            for line in file:
                task_name, completed = line.strip().split("|")
                tasks.append({
                    "task": task_name,
                    "completed": completed == "True"
                })
    except FileNotFoundError:
        pass
def save_tasks():
    with open(TASKS_FILE, "w") as file:
        for task in tasks:
            file.write(f"{task['task']}|{task['completed']}\n")
def display_tasks():
    if not tasks:
        print("\nYour to-do list is empty.")
    else:
        print("\nTo-Do List:")
        for i, task in enumerate(tasks, start=1):
            status = "Done" if task["completed"] else "Not Done"
            print(f"{i}. {task['task']} ({status})")
def add_task(task_name):
    tasks.append({
        "task": task_name,
        "completed": False
    })
    save_tasks()
    print(f"Task '{task_name}' added successfully.")
def mark_completed(task_number):
    if 1 <= task_number <= len(tasks):
        tasks[task_number - 1]["completed"] = True
        save_tasks()
        print("Task marked as completed.")
    else:
        print("Invalid task number.")
def remove_task(task_number):
    if 1 <= task_number <= len(tasks):
        removed = tasks.pop(task_number - 1)
        save_tasks()
        print(f"Task '{removed['task']}' removed.")
    else:
        print("Invalid task number.")
load_tasks()
while True:
    print("\n----- TO-DO LIST MENU -----")
    print("1. Display Tasks")
    print("2. Add Task")
    print("3. Mark Task as Completed")
    print("4. Remove Task")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")
    if choice == "1":
        display_tasks()
    elif choice == "2":
        task_name = input("Enter task name: ")
        add_task(task_name)
    elif choice == "3":
        display_tasks()
        try:
            task_number = int(input("Enter task number to mark completed: "))
            mark_completed(task_number)
        except ValueError:
            print("Please enter a valid number.")
    elif choice == "4":
        display_tasks()
        try:
            task_number = int(input("Enter task number to remove: "))
            remove_task(task_number)
        except ValueError:
            print("Please enter a valid number.")
    elif choice == "5":
        print("Thank you for using the To-Do List App!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")
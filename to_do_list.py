# Simple To-Do List

tasks = []

#TO DO LIST OPERATION 

while True:
    print("=== TO-DO LIST ===")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")

    choice = input("Choose an option (1-3): ")

    if choice == "1":
        if not tasks:
            print("No tasks available.")
        else:
            print("Your Tasks:")

            count = 1
            for task in tasks:
                print(count, task)
                count += 1

    elif choice == "2":
        task = input("Enter a new task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "3":                                 
        if not tasks:
            print("No tasks to remove.")
        else:
            task = input("Enter the task to remove: ")
            if task in tasks:
                tasks.remove(task)
                print("Task removed successfully!")
            else:
                print("Task not found.")
#---------------------------
# Project: To-Do List Application
# Developed by: Lavisha
# Internship: Decode Labs
# Language: Python
#---------------------------
tasks=[]

def add_task():
    task = input("Enter a new task: ").strip()
    if task:
         tasks.append(task)
         print(f"\nTask '{task}' added successfully!")
    else:
        print("Task cannot be empty. Please try again.")

def view_tasks():
    if tasks:
        print("===========Your tasks=========:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
        print("================================")
    else:
        print("No tasks to display.")

def delete_task():
    if tasks:
        view_tasks()
        try:
            task_num=int(input("Enter the task number to delete: "))

            if 1<= task_num <= len(tasks):
                removed_task=tasks.pop(task_num-1)
                print(f"\nTask '{removed_task}' deleted successfully!")
            else:
                print("Invalid task number. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a valid task number.")
    else:
        print("No tasks to delete.")

def total_tasks():
    print(f"Total number of tasks: {len(tasks)}")


def main():
    while True:
        print("\n=============To-Do List Application=============")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Total Tasks")
        print("5. Exit")
        print("===============================================")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            add_task()

        elif choice == '2':
            view_tasks()

        elif choice == '3':
            delete_task()

        elif choice == '4':
            total_tasks()

        elif choice == '5':
            print("Exiting the application. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()
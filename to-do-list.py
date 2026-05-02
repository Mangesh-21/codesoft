def main():

    tasks = []
    #***********************************************to do list **********************
    while True:
        print("1. Add Task")
        print("2. Show Task")
        print("3. Mark Task as Done ")
        print("4. Exit")
        choice = input("Enter your choice :")

        if choice == '1':
            print()
            ntasks = int(input("How many task you want to add :"))

            for i in range(ntasks):
                task = input("enter the task: ")
                tasks.append({"task": task, "done": False})
                print("Task added!")

        elif choice =='2':
            print("\nTask:")
            for index, task in enumerate(tasks):
                status = "Done" if task["done"] else " not Done"
                print(f"{index + 1}. {task['task']} - {status}")

        elif choice =='3':
            task_index =int(input("Enter the task no to mark as done:")) - 1
            if 0 <= task_index < len(tasks):
                tasks[task_index]['done'] = True
                print("Task marked as done!")
            else:
                print("Invalid task number.")

        elif choice == '4':
            print("exiting the To-Do List.")
            break

        else:
            print("Invalid choice. Please try again.")



if __name__ == "__main__":
    main()
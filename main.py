def save_tasks():
    with open("tasks.txt",'w') as file:
        for task in tasks:
            file.write(task + '\n')
tasks = []
try:
    with open('tasks.txt', 'r') as file:
       tasks =  [line.strip() for line in file.readlines()]
except FileNotFoundError:
    tasks = []

while True:
    print('\n---TO DO APP---')
    print("Press 1 for Adding task")
    print("Press 2 for Viewing task")
    print("Press 3 for Delete task")
    print("Press 4 for Exit task")

    choice = int(input("Enter Your choice: "))

    if choice == 1:
        Press_1 = input("Enter your task: ")
        tasks.append(Press_1)
        save_tasks()
        
    elif choice == 2:
        for index,value in enumerate(tasks):
            print(f"Index_{index}: {value}")
        
    elif choice == 3:
        if not tasks:
            print("No task to del")
        else:    
            for index,value in enumerate(tasks):
                print(f"Index_{index}: {value}")

            try:
                delete_task = int(input("Enter the task you want del: "))
                
                if 0 <= delete_task < len(tasks):
                    tasks.pop(delete_task)
                    print("Task deleted successfully")
                else: 
                    print("invalid Index")

            except ValueError:
                print("Please enter a number")
    elif choice == 4:
        print("Exit")
        break
    else:
        print("Invalid Choice")
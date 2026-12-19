my_tasks=[]
print("WELCOME TO TODO LIST SYSTEM !!")

while True:
    print("=========MENU=========")
    print("1.To add tasks")
    print("2.View your tasks")
    print("3.Remove the task")
    print("4.EXIT..")

    choice=int(input("Enter the choice:-"))

    if(choice==1):
        Id=int(input("Enter the id of your task:"))
        task=input("Enter the task:")
        status=input("Enter the Status(completed/not completed):")

        Tasks={"ID":Id,
          "Task":task,
          "Status":status.lower()=="completed"}

        my_tasks.append(Tasks)
        print("Task Added Successfully !!")
        print("\n=================================")

    elif(choice==2):
        for index,tasks in enumerate(my_tasks,start=1):
            if Tasks["Status"]:
                status="Completed"
            else:
                status="Pending"
            print(f"{index}.\t{tasks['Task']} -> {status}")
        print("\n=================================")

    elif(choice==3):
        task_number=int(input("Enter the task number to be deleted:"))  
        if 1<=task_number<=len(my_tasks[task_number-1]):
            removed_tsk=my_tasks.pop(task_number-1)
            print(f"Task '{removed_tsk['Task']}' deleted successfully !!")
        else:
            print("Invalid task number !!")
            print("\n=================================")

    elif(choice==4):
        print("\nThanku for using the todo-list system. EXITING.....")
        break
    else:
        print("invalid choice !!")

print("TODOLIST PROJECT")
class ToDolist:
    def __init__(self):
    #initialize an empty list to stores the tasks.
        self.tasks=[]

    def add_task(self,task):
        #add a new task as a dictionary with 'done' status set
        self.tasks.append({"task":task,"done":False})
        print(f"task'{task}'added successfully")
    def remove_task(self,task):
        #try to find the task in the list and remove it
        for t in self.tasks:
            if t["task"]==task:
                self.tasks.remove(t) 
                print("task removed successfully")
                return #exit after removing to avoid 
        print("task is not found")   
    def display_task(self):
        #display all tasks along with their status
        if self.tasks:
            print("your to-do list")
            for index, task in enumerate(self.tasks, start=1):
                status = "done" if task['done'] else "not done"
                print(f"{index}.{task['task']}-{status}")
        else:
            print("your to-do list is empty")
    def mark_complete(self, task):
        #ask the user to enter the task num to mark its done
        task_index = int(input("enter the task number to mark as done"))
        if 0 <= task_index < len(self.tasks):
            self.tasks[task_index]["done"]=True
            print("task marked as done")
        else:
            print("invalid task number")
#main function to run the to-do list application
def main():
    #create an instance of todolist
    todo_list=ToDolist()

    while True:
        #display menu options for use
        print("\nchoose an option:")
        print("1.add task")
        print("2.remove task")
        print("3.display tasks")
        print("4.mark task as completed")
        print("5.exit")
        #choice get user
        choice = input("enter your choice:")
        if choice == "1":
            #add a new task
            task = input("enter the task to add:")
            todo_list.add_task(task)
        elif choice == "2":
            #show the current task list
            task = input("enter the task remove:")
            todo_list.remove_task(task)
        elif choice == "3":
            #show the current task list
            todo_list.display_task()
        elif choice == "4":
            # mark a task ascompleted(by num)
            todo_list.mark_complete(None)
        elif choice == "5":
            #exist the loop and end the program
            print("exist app")
        else:
            print("invalid choice.please enter a valid option")
main()               

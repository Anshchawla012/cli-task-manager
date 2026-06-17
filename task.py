import json
import os



class Task:
    task_id_counter = 0
    def __init__(self, task_name, completed=False, id=None):
        if id is not None:
            self.id = id
            if Task.task_id_counter < id:
              Task.task_id_counter = id
        
        else:
             Task.task_id_counter+=1
             self.id=Task.task_id_counter
        self.task_name=task_name
        self.completed=completed
    def __str__(self):
        if self.completed: 
          return f"[Completed] #{self.id}. {self.task_name}"
        else:
            return f"[Pending] #{self.id}. {self.task_name}"
    def __eq__(self,other):
        if isinstance(other, Task): 
            return self.id== other.id
        else:
            return NotImplemented
        
    def to_dict(self):
        return {
        "id": self.id,
        "task_name": self.task_name,
        "completed": self.completed
    }

    @classmethod
    def from_dict(cls,data):
       return cls(task_name=data["task_name"], completed=data["completed"], id=data["id"])
    
class TaskStore:

    def __init__(self, filename):
        self.filename = filename

    def load(self):
        if os.path.exists(self.filename)==False:
            self.make()
            return[]
        else:
            with open(self.filename,"r") as f:                  
                data=json.load(f)
                return [Task.from_dict(item) for item in data]

    def make(self):
        if  os.path.exists(self.filename)==False:
            with open(self.filename,"w") as f:
              json.dump([],f)

    def save(self,tasks):
        with open(self.filename,"w") as f:                  
            json.dump([task.to_dict() for task in tasks],f)


class TaskManager:
    def __init__(self):
        self.store = TaskStore("Task.json")
        self.tasks = self.store.load()

    def create(self,name):
        new_task = Task(name)              
        updated_tasks = self.tasks.copy()  
        updated_tasks.append(new_task)     
        self.store.save(updated_tasks)     
        self.tasks = updated_tasks  

    def read(self):
        for item in self.tasks:
            print(item)


    def update(self,task_id,if_completed):
        for  item in self.tasks:
            if item.id == task_id:
                item.completed = if_completed
                self.store.save(self.tasks)
                return

        print("Task not found")

    def delete(self, task_id):
        for item in self.tasks:
            if item.id == task_id:
                self.tasks.remove(item)
                self.store.save(self.tasks)
                return

        print("Task not found")

def main():
    n=0
    manager=TaskManager()
    while(n!=5):
        print("Welcome to Task Manager")
        print("------------------------")
        print("1. Add task")
        print("2. List all tasks")
        print("3. Mark task complete")
        print("4. Delete task")
        print("5. Exit")
        try:
            n=int(input("Enter your choice:"))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue    
        if n==1:
            try:
                name=input("task name:- ")
            
                if name.strip()=="":
                    raise ValueError("Task name cannot be empty")
                    
            except ValueError:
                print("Invalid input. Please enter a string.")
                continue
            manager.create(name)

        
        elif n==2:
            manager.read()
        elif n==3:
            try:
                id=int(input("Which task have you completed enter its id"))
            except ValueError:
                print("Invalid input. Please enter a number.")
                continue
            manager.update(id,True)
        elif n==4:
            try:
                id=int(input("Which task which you want to delete enter its id"))
            except ValueError:
                print("Invalid input. Please enter a number.")
                continue
            manager.delete(id)
        elif n==5:
            exit()

if __name__ == "__main__":
    main()

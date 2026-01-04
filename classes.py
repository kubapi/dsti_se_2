class Task:
    _id_counter = 0
    
    def __init__(self, description, programmer, estimated_hours):
        Task._id_counter += 1
        self.id = Task._id_counter
        self.description = description
        self.programmer = programmer
        self.workload = estimated_hours
        self.status = False 
    
    def is_finished(self):
        return self.status
    
    def mark_finished(self):
        self.status = True
    
    def __str__(self):
        status_str = "FINISHED" if self.status else "NOT FINISHED"
        return f"{self.id}: {self.description} ({self.workload} hours), programmer {self.programmer} {status_str}"

class OrderBook:
    def __init__(self):
        self.tasks = []
    
    def add_order(self, description, programmer, estimated_hours):
        task = Task(description, programmer, estimated_hours)
        self.tasks.append(task)
    
    def mark_finished(self, task_id):
        task = self._find_task_by_id(task_id)
        if task is None:
            raise ValueError(f"Task with id {task_id} not found")
        task.mark_finished()
    
    def _find_task_by_id(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def finished_orders(self):
        return [task for task in self.tasks if task.is_finished()]
    
    def unfinished_orders(self):
        return [task for task in self.tasks if not task.is_finished()]
    
    def all_orders(self):
        return self.tasks
    
    def programmers(self):
        result = {}
        for task in self.tasks:
            if task.programmer not in result:
                result[task.programmer] = []
            result[task.programmer].append(task.id)
        return result
    
    def status_of_programmer(self, programmer_name):
        # returns a tuple finished_count, unfinished_count, finished_hours, unfinished_hours
        finished_count = 0
        unfinished_count = 0
        finished_hours = 0
        unfinished_hours = 0
        programmer_exists = False
        
        for task in self.tasks:
            if task.programmer == programmer_name:
                programmer_exists = True
                if task.is_finished():
                    finished_count += 1
                    finished_hours += task.workload
                else:
                    unfinished_count += 1
                    unfinished_hours += task.workload
        
        if not programmer_exists:
            raise ValueError(f"Programmer {programmer_name} not found")
        
        return (finished_count, unfinished_count, finished_hours, unfinished_hours)
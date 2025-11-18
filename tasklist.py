from task import Task

class TaskList:
    """Attributes: 
    _tasklist : Task[]
    _n: int"""

    def __init__(self):
        self._tasklist = []
        with open("tasklist.txt") as file:
            line = file.readline()
            while line: 
                line = line.strip().split(',')
                task = Task(line[0], line[1], line[2])
                self._tasklist.append(task)
                line = file.readline()
            self._tasklist.sort()

    def add_task(self,desc,date,time):
        task = Task(desc, date, time)
        self._tasklist.append(task)
        self._tasklist.sort()

    def get_current_task(self): 
        return self._tasklist[0]
    
    def __iter__(self):
        self._n = -1
        return self
    
    def __len__(self):
        return len(self._tasklist)

    def __next__(self):
        self._n += 1
        if(self._n >= len(self)):
            raise StopIteration
        else:
            return self._tasklist[self._n]

    def mark_complete(self):
        current = self.get_current_task()
        self._tasklist.remove(self.get_current_task())
        return current
    
    def save_file(self): 
        with open("tasklist.txt", 'w') as file: 
            for item in self._tasklist: 
                file.write(repr(item))
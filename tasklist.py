from task import Task

class TaskList:
    """
    Represents a list of tasks, providing functionality to manage and persist tasks.

    Attributes:
        _tasklist (list[Task]): A list of Task objects.
        _n (int): An iterator index for traversing the task list.
    """

    def __init__(self):
        """
        Initializes the TaskList instance by loading tasks from 'tasklist.txt'.

        Reads tasks from the file, creates Task objects, and sorts them by due date and time.
        """
        self._tasklist = []
        with open("tasklist.txt",) as file:
            line = file.readline()
            while line: 
                line = line.strip().split(',')
                task = Task(line[0], line[1], line[2])
                self._tasklist.append(task)
                line = file.readline()
            self._tasklist.sort()

    def add_task(self,desc,date,time):
        """
        Adds a new task to the task list and sorts the list.

        Args:
            desc (str): The description of the task.
            date (str): The due date in MM/DD/YYYY format.
            time (str): The due time in HH:MM format.
        """
        task = Task(desc, date, time)
        self._tasklist.append(task)
        self._tasklist.sort()

    def get_current_task(self):
        """
        Retrieves the current task (the first task in the sorted list).

        Returns:
            Task: The current task.
        """
        return self._tasklist[0]
    
    def __iter__(self):
        """
        Initializes the iterator for the task list.

        Returns:
            TaskList: The instance itself as an iterator.
        """
        self._n = -1
        return self
    
    def __len__(self):
        """
        Returns the number of tasks in the task list.

        Returns:
            int: The number of tasks.
        """
        return len(self._tasklist)

    def __next__(self):
        """
        Retrieves the next task in the iteration.

        Returns:
            Task: The next task in the list.

        Raises:
            StopIteration: If there are no more tasks to iterate over.
        """
        self._n += 1
        if(self._n >= len(self)):
            raise StopIteration
        else:
            return self._tasklist[self._n]

    def mark_complete(self):
        """
        Marks the current task as complete by removing it from the list.

        Returns:
            Task: The task that was marked as complete.
        """
        current = self.get_current_task()
        self._tasklist.remove(self.get_current_task())
        return current
    
    def save_file(self):
        """
        Saves the current task list to 'tasklist.txt'.

        Writes each task in the list to the file in a comma-separated format.
        """
        with open("tasklist.txt", 'w') as file: 
            for item in self._tasklist: 
                file.write(repr(item))
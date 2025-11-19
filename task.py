class Task:
    """
    Represents a task with a description, due date, and time.

    Attributes:
        _description (str): The description of the task.
        _date (str): The due date in MM/DD/YYYY format.
        _time (str): The due time in HH:MM format.
    """

    def __init__(self, desc, date, time):
        """
        Initializes a Task instance.

        Args:
            desc (str): The description of the task.
            date (str): The due date in MM/DD/YYYY format.
            time (str): The due time in HH:MM format.
        """
        self._description = desc
        self._date = date
        self._time = time

    @property
    def date(self):
        """
        Returns the due date of the task.

        Returns:
            str: The due date in MM/DD/YYYY format.
        """
        return self._date
    
    def __str__(self):

        """
        Returns a string representation of the task.

        Returns:
            str: Description with due date and time.
        """
        return self._description + " - Due: " + self._date + " at " + self._time
    
    def __repr__(self):
        """
        Returns a string representation for debugging.

        Returns:
            str: Comma-separated values of description, date, and time.
        """
        return f"{self._description},{self._date},{self._time}\n"
    def __lt__(self, other):
        """
        Compares this task with another based on due date and time.

        The comparison order is: year, month, day, hour, minute, then description.

        Args:
            other (Task): Another Task instance to compare with.

        Returns:
            bool: True if this task is earlier than the other, False otherwise.
        """
        
        #compare year
        if(self._date[6:] < other._date[6:]):
            return True
        elif(self._date[6:] > other._date[6:]):
            return False

        #compare month
        elif(self._date[0:2] < other._date[0:2]):
            return True
        elif(self._date[0:2] > other._date[0:2]):
            return False
        
        #compare day
        elif(self._date[3:5] < other._date[3:5]):
            return True
        elif(self._date[3:5] > other._date[3:5]):
            return False
        
        #compare hour
        elif(self._time[0:2] < other._time[0:2]):
            return True
        elif(self._time[0:2] > other._time[0:2]):
            return False
        
        #compare minute
        elif(self._time[3:] < other._time[3:]):
            return True
        elif(self._time[3:] > other._time[3:]):
            return False
        return self._description < other._description
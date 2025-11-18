class Task:
    """Attributes: 
    _description: string
    <<get>> _date: string MM/DD/YYYY
    _time: string HH:MM""" 

    def __init__(self, desc, date, time):
        self._description = desc
        self._date = date
        self._time = time

    @property
    def date(self):
        return self._date
    
    def __str__(self):
        return self._description + " - Due: " + self._date + " at " + self._time
    
    def __repr__(self):
        return f"{self._description},{self._date},{self._time}\n"
    def __lt__(self, other):
        """year: _date[6:]
            month: _date[0:2]
            day: _date[3:5]
            
            hour: _time[0:2]
            minute: _time[3:]"""
        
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
"""
CECS 277 – Lab 13 – Iterator
11/19/2025

Group 4
Group members:
Thanh Phat Bui
Ha Gia Bao Hoang

Description:
Task List
Create a program that maintains a task list for the user. The user should be able to view the
current task, list all of the tasks, mark the current task complete, search by date, or to add a new
task. The program will read the list from a file (tasklist.txt) when the program begins and then
store the updated list by overwriting the old contents when the user quits the program.
"""
from tasklist import TaskList
import check_input

def save_and_quit(tasks: TaskList):
    """
    Saves the current task list to the file and exits the program.

    Args:
        tasks (TaskList): The task list to save.
    """
    tasks.save_file()
    print("Saving List...")
def display_current_task(tasks: TaskList):
    """
    Displays the current task (the first task in the list).

    Args:
        tasks (TaskList): The task list to display the current task from.
    """
    if(len(tasks) <= 0): 
        print("Tasks List is empty")
    else:
        print(tasks.get_current_task())

def display_all_task(tasks: TaskList):
    """
    Displays all tasks in the task list.

    Args:
        tasks (TaskList): The task list to display.
    """
    if(len(tasks) <= 0): 
        print("Tasks List is empty")
    else:
        for index, task in enumerate(tasks):
            print(index + 1, end='. ')
            print(task)
def mark_current_complete(tasks: TaskList):
    """
    Marks the current task as complete and removes it from the list.

    Args:
        tasks (TaskList): The task list to modify.
    """
    if(len(tasks) <= 0): 
        print("Tasks List is empty")
    else:
        print("Marking current task as complete")
        print(tasks.mark_complete())
        print("New current task is: ")
        if(len(tasks) <= 0):
            print("None")
        else: 
            display_current_task(tasks)
def search_by_date(tasks: TaskList):
    """
    Searches for tasks due on a specific date and displays them.

    Args:
        tasks (TaskList): The task list to search.
    """
    if(len(tasks) <= 0): 
        print("Tasks List is empty")
    else:
        print("Enter date to search")
        date = get_date()
        print(f"Tasks due on {date}")
        for index,task in enumerate(tasks): 
            if(task.date == date): 
                print(index + 1, end = '. ')
                print(task)


def get_date(): 
    """
    Prompts the user to enter a date in MM/DD/YYYY format.

    Returns:
        str: The formatted date string.
    """
    # use the zfill() to fill numbers with zero
    month = str(check_input.get_int_range("Enter month: ",1,12)).zfill(2)
    day = str(check_input.get_int_range("Enter day: ",1,31)).zfill(2)
    year = str(check_input.get_int_range("Enter year: ",2000,2100))
    return month + "/" + day + "/" + year

def get_time():
    """
    Prompts the user to enter a time in HH:MM format.

    Returns:
        str: The formatted time string.
    """
    hour = str(check_input.get_int_range("Enter hour: ", 0,23)).zfill(2)
    minute = str(check_input.get_int_range("Enter minute: ", 0 ,59)).zfill(2)
    return hour + ":" + minute

def add_new_task(tasks: TaskList):
    """
    Prompts the user to add a new task to the task list.

    Args:
        tasks (TaskList): The task list to add the new task to.
    """
    description = input("Enter a task: ")
    print("Enter due date")
    date = get_date()
    print("Enter time: ")
    time = get_time()

    tasks.add_task(description,date, time)
def main():
    tasks = TaskList()
    while True: 
        print("-Tasklist-")
        print(f"Tasks to complete: {len(tasks)}")
        print("1. Display current task")
        print("2. Display all task")
        print("3. Mark current task complete")
        print("4. Add new Task")
        print("5. Search by date")
        print("6. Save and quit")
        match check_input.get_int_range("Enter a choice: ", 1,6): 
            case 6: 
                save_and_quit(tasks)
                return
            case 1: 
                print("Current task is:")
                display_current_task(tasks)
            case 2: 
                display_all_task(tasks)
            case 3: 
                mark_current_complete(tasks)
            case 4: 
                add_new_task(tasks)
            case 5: 
                search_by_date(tasks)



if __name__ == "__main__":
    main()
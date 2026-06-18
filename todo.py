import json


# Saves the task list to a JSON file with an indentation of 4 spaces
def save_file(taskList):
    with open("tasks.json", "w") as file:
        json.dump(taskList, file, indent=4)
        
# Reordering the task number to avoid confusion and maintain sequential order
def reOrder(taskList):
    if not taskList:
        return
    cnt = 1
    for i in taskList:
        if i["key"] != cnt:
            i["key"] = cnt
        cnt+=1
    save_file(taskList)

# Adds a new task to the task list with an incremented key
def addTask(taskList):
    tempDict = {}
    if not taskList:
        tempDict["key"] = 1
    else:
        tempDict["key"] = taskList[-1]["key"] + 1
    tempDict["value"] = input("Enter your task:")
    taskList.append(tempDict)
    save_file(taskList)

# Clears the task with the task number and reorders them using reOrder()
def clearTask(taskList):
    if not taskList:
        print("Your to-do list is empty!")
        return
    for i in taskList:
        print(i["key"],i["value"])
    try:
        number = int(input("Enter the number of the desired task to be removed:"))
        if not (1 <= number <= len(taskList)): raise ValueError("Number is invalid")
    except ValueError:
        print("Not a valid input.")
        return
    for i in taskList:
        if i["key"] == number:
            taskList.remove(i)
            print("Removed the task successfully")
            reOrder(taskList)
            break

# Displays the task with key and its name
def displayTask(taskList):
    if not taskList:
        print("Your to-do list is empty!")
        return
    for i in taskList:
        print(i["key"], i["value"])


# Exit function which triggers when the program is getting closed
def exitFunc(taskList):
    with open("tasks.json","w") as file:
        json.dump(taskList,file, indent=4)
    return


taskList = []
try:
    with open("tasks.json", "r") as f:
        taskList = json.load(f)
except:
    # Creation of file if file is missing or if it is a first time launch
    fout = open("tasks.json", "w")
    fout.close()

while True:
    try:
        print("To-Do List")
        print("1.Add task")
        print("2.Clear task")
        print("3.Display task")
        print("4.Exit")
        ch = int(input("Enter your choice:"))
        if ch == 1:
            addTask(taskList)
        elif ch == 2:
            clearTask(taskList)
        elif ch == 3:
            displayTask(taskList)
        elif ch == 4:
            exitFunc(taskList)
            break
        else:
            print("Invalid option")
    except ValueError:
        print("Not a valid input")
import json
import os

def loadExpenses():
    if os.path.exists("expense_tracker_file.json"):
        try:
            with open("expense_tracker_file.json", "r") as expense_tracker_file:
                expense_list = json.load(expense_tracker_file)
                return expense_list
        except(json.JSONDecodeError, FileNotFoundError):
            print("Data corrupt! \nOld file saved as expense_backup.json !")
            os.replace("expense_tracker_file.json", "expense_backup.json")
            expense_list=[]
            return expense_list
    else:
        expense_list=[]
        return expense_list
expenses = loadExpenses()

def ask_amount():
    while True:
        try:
            amount = float(input("Enter the expense value: "))
        except ValueError:
            print("Invalid Input!")
            continue
        if amount > 0:
            return amount
        print("Only positive values are allowed!")

def ask_yes_no():
    while True:
        answer = input("Would you like to add more(y/n)? : ").lower()
        if answer in ("y", "n"):
            return answer
        print("Invalid input! Retry")

def saveExpense(expense_list):
    with open("expense_tracker_file.json", "w") as expense_tracker_file:
        json.dump(expense_list, expense_tracker_file)

def addExpense(expenses):
    print("++++++ Add Expense ++++++")

    subject = input("what was it spent on: ")
    amount = ask_amount()
    category = input("Category: ")
    expenses.append({"name":subject, "amount":amount, "category":category})

    saveExpense(expenses)

def showExpenses(expenses):
    total = 0.0
    for expense in expenses:
        print(expense["name"], expense["amount"], expense["category"])
        total += expense["amount"]
    print("++++++ Total ++++++")
    print("Total: ", total)

optionMain = None
while optionMain!=3:
    print("====================")
    print("    Expense-Menu    ")
    print("....................")
    print(" 1. Add       ")
    print(" 2. Show All")
    print(" 3. Quit")
    try:
        optionMain=int(input("Input choice(1, 2 or 3): "))
    except ValueError:
        print("Option Invalid!\nRetry.")
        continue

    addMore=None    #for further loops
    while optionMain==1 or addMore==True:
        addExpense(expenses)
        #calling ask_yes_no
        optionAddMore = ask_yes_no()
        if optionAddMore == "y":
            addMore=True
        else:
            break

    if optionMain == 2:
        showExpenses(expenses)

    if optionMain == 3:
        print("Quiting . . .")
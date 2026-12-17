import json
import os

def load_expense():
    global expense_list
    if os.path.exists("expense_tracker_file.json"):
        try:
            with open("expense_tracker_file.json", "r") as expense_tracker_file:
                expense_list = json.load(expense_tracker_file)
            # print(expense_list)
        except(json.JSONDecodeError, FileNotFoundError):
            expnese_list=[]
    else:
        expense_list=[]

def saveExpense(expense_list):
    with open("expense_tracker_file.json", "w") as expense_tracker_file:
        json.dump(expense_list, expense_tracker_file)

def addExpense():
    # #to input multiple expense in one go
    # n = int(input("Enter number of distinct expenses you want to add:"))

    # # #adding basic: list
    # for i in range(n):
    # #     try:
    # #         if os.path.exists("expense_tracker_file.json"):
    # #             with open("expense_tracker_file.json", "r") as expense_tracker_file:
    # #                 exp ense_list = json.load(expense_tracker_file)
    # #     except (json.JSONDecodeError,FileNotFoundError):
    # #         expense_list=[]
    print("++++++ Add Expense ++++++")
    load_expense()

    expense_subject = input("what was it spent on: ")
    expense_value = float(input("How much was spent: "))
    expense_category = input("Category: ")
    expense_list.append({"name":expense_subject, "amount":expense_value, "category":expense_category})

    saveExpense(expense_list)

    
# print(expense)
def showExpenses():
    #total declaration/initialization
    total=0
    #display expenses
    for expense in expense_list:
        print(expense["name"], expense["amount"], expense["category"])
        total += expense["amount"]

    #printing total
    print("Total expense = ", total)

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
        addExpense()
        def addExpenseLoop():
            try:
                optionAddMore = input("Would you like add more?(y/n): ")
                if optionAddMore in "ynYN":
                    return optionAddMore
                else:
                    raise ValueError
            except ValueError:
                print("Invalid Input!")
                return addExpenseLoop()
        optionAddMore = addExpenseLoop()
                
        if optionAddMore.lower() == "y":
            addMore=True
        else:
            break
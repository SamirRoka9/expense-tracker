import json
import os

#to input multiple expense in one go
n = int(input("Enter number of distinct expenses you want to add:"))

#adding basic: list
if os.path.exists("expense_tracker_file.json"):
    try:
        with open("expense_tracker_file.json", "r") as expense_tracker_file:
            expense_list = json.load(expense_tracker_file)
        # print(expense_list)
    except(json.JSONDecodeError, FileNotFoundError):
        expnese_list=[]
else:
    expense_list=[]

for i in range(n):
    try:
        if os.path.exists("expense_tracker_file.json"):
            with open("expense_tracker_file.json", "r") as expense_tracker_file:
                expense_list = json.load(expense_tracker_file)
    except (json.JSONDecodeError,FileNotFoundError):
        expense_list=[]

    print("Enter for ",i+1)
    expense_subject = input("what was it spent on: ")
    expense_value = float(input("How much was spent: "))
    expense_category = input("Category: ")
    expense_list.append({"name":expense_subject, "amount":expense_value, "category":expense_category})
    
    with open("expense_tracker_file.json", "w") as expense_tracker_file:
        json.dump(expense_list, expense_tracker_file)
    
# print(expense)

#total declaration/initialization
total=0
#display expenses
for expense in expense_list:
    print(expense["name"], expense["amount"], expense["category"])
    total += expense["amount"]

#printing total
print("Total expense = ", total)
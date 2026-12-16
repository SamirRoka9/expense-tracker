#to input multiple expense in one go
n = int(input("Enter number of distinct expenses you want to add:"))

#adding basic: list
expense_list = []

for i in range(n):
    print("Enter for ",i+1)

    expense_subject = input("what was it spent on: ")
    expense_value = float(input("How much was spent: "))
    expense_category = input("Category: ")
    expense_list.append({"name":expense_subject, "amount":expense_value, "category":expense_category})
# print(expense)

#total declaration/initialization
total=0
#display expenses
for expense in expense_list:
    print(expense["name"], expense["amount"], expense["category"])
    total += expense["amount"]

#printing total
print("Total expense = ", total)
#to input multiple expense in one go
n = int(input("Enter number of distinct expenses you want to add:"))

#adding basic: list
expense_list = []

for i in range(n):
    print("Enter for ",i+1)

    expense_subject = input("what was it spent on: ")
    expense_value = float(input("How much was spent: "))
    expense_list.append({expense_subject:expense_value})
# print(expense)

#total declaration/initialization
total=0
#display expenses
for i in expense_list:
    for key,value in i.items():
        print(key,value)
        total+=value

#printing total
print("Total expense = ", total)
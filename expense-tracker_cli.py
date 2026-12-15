#to input multiple expense in one go
n = int(input("Enter number of distinct expenses you want to add:"))

#adding basic: dictionary
expense_dict = {}

for i in range(n):
    print("Enter for ",i+1)

    expense_subject = input("what was it spent on: ")
    expense_value = float(input("How much was spent: "))
    expense_dict[expense_subject]=expense_value
    
print(expense_dict)

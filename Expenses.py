def add_expense(filename, amount, description):
    try:
        with open(filename,'a') as file:
            file.write(f"{amount}, {description}\n")
            print(f"Added expense: $ {amount},for {description} \n")
    except Exception as e:
        print(f"An error occured: {e} ")
def view_expenses(filename):
    try:
        with open(filename,'r') as file:
            lines= file.readlines()
            total=0
            for line in lines:
                amount,description=line.strip().split(',')
                print(f"{amount} € - {description}")
                total+= round(float(amount),2)
            print(f"Total Expenses: $ {total}")
    except Exception as e :
        print(f"an error occured: {e}")
def main():
    while True:
        print("\n Simple Expense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        choice= input("Enter your choice")
        if choice =="1":
            try:
                amount= float(input("Enter expense amount: $"))
                description= input("Enter expense description")
                add_expense("expenses.txt", amount, description)
            except ValueError as e:
                print("Please enter a valid number for the amount!")
        elif choice=='2':
            view_expenses('expenses.txt')
        elif choice =="3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose 1,2 or 3.")

main()

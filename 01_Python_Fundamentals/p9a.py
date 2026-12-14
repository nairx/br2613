IntialBalance=5000
while True:
    print("=========Bank Management System=========")
    print("1.Deposit")
    print("2.Withdraw")
    print("3.View Balance")
    print("4.Exit")
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            amount = int(input("Enter amount to deposit: "))
            IntialBalance += amount
            print(f"Amount deposited successfully. Current balance: {IntialBalance}")
        case 2:
            amount = int(input("Enter amount to withdraw: "))
            if amount <= IntialBalance:
                IntialBalance -= amount
                print(f"Amount withdrawn successfully. Current balance: {IntialBalance}")
            else:
                print("Insufficient balance")
        case 3:
            print(f"Current balance: {IntialBalance}")
        case 4:
            print("Thank you for using the Bank Management System")
            break
        case _:
            print("Invalid choice")
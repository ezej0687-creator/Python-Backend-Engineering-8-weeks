def banking_system():
    print("\n")
    print("===== WELCOME TO JOSHTECH BANK =====")
    print("\n")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    
    balance = 150000
    option = int(input("Select an option: "))
    while True:
        if option < 1 or option > 4:
            print("Choice an option 1-4, try again!")
            option = int(input("Select an option: "))
            continue
        else:
            print(f"Option {option} Selected")
            break
    while option == 1:
        print("1. Check Balance")
        print(f"Balance: ₦{balance:,}")
        break
    while option == 2:
        print("2. Deposit Money")
        deposit = int(input("Enter deposit Amount: "))
        balance = banking_deposit(deposit, balance)
        break
    while option == 3:
        print("3. Withdraw Money")
        withdraw = int(input("Enter withdraw Amount: "))
        balance = banking_withdraw(withdraw, balance)
        break
    while option == 4:
        print("4. Exit")
        print("Thank you for banking with JoshTech!")
        break
def banking_deposit(deposit, balance):
    while True:
        if deposit < 100:
            print("Deposit should be above ₦100")
            deposit = int(input("Enter deposit Amount: "))
            continue
        else:
            print(f"₦{deposit:,} Approved")
            break
    balance += deposit
    print(f"Balance: ₦{balance:,}")

def banking_withdraw(withdraw, balance):
    
    while True:
        if withdraw < 100:
            print("Insufficient Fund, please try again!")
            withdraw = int(input("Enter withdraw Amount: "))
            continue
        elif withdraw > balance:
            print("Withdraw should be above ₦100")
            withdraw = int(input("Enter withdraw Amount: "))
            continue
        else:
            print(f"Withdrawal {withdraw:,} Approved!")
            break
    balance -= withdraw
    print(f"Balance: ₦{balance:,}")
banking_system()
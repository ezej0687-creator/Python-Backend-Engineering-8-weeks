def atm_system():
    amount = int(input("Enter withdrawal amount: "))
    balance = 150000
    while True:
        if amount < 100:
            print("Minimum withdrawal is ₦100. Please try again!")
            amount = int(input("Enter withdrawal amount: "))
            continue
        elif amount > balance:
            print("Insufficient Fund, please try again!")
            amount = int(input("Enter withdrawal amount: "))
            continue
        else:
            print("Transaction Approved")
            break
    remaining_balance = balance - amount
    print("\n")
    print(f"Amount Withdrawn: ₦{amount:,}")
    print(f"Remaining Balance: ₦{remaining_balance:,}")
atm_system()
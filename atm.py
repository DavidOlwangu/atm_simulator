# ATM Simulator
# CAPSTONE (Solo Project)

secret_pin = "1234" # Default pin to the account
balance = 5000   # Starting balance in the account
attempts = 0     # NUmber of pin attempts

# PIN VALIDATION
while attempts < 3:
    entered_pin = (input("\nEnter your pin: "))
    if entered_pin == secret_pin:
        print("Login successful!\n")
        break
    else:
        attempts += 1               # Add number of wrong pin attempts
        print("Wrong pin. Attempts left:", 3 - attempts)
if attempts == 3:
    print("\nAccount locked! Too many attempts!\n")
else:

    # MAIN MENU
    while True:
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        option = input("Choose an option(1-4): " )

        # Check Balance
        if option == "1":
            print("\nYour balance is: ", balance)
            break

        # Deposit money
        elif option == "2":
            amount = int(input("\nEnter amount to deposit: "))
            balance += amount
            print("\nSuccessfully deposited. New balance is: ", balance)
            break
            
        # Withdraw money
        elif option == "3":
            amount = int(input("\nEnter amount to withdraw: "))
            if amount > balance:
                print("\nInsufficient balance to withdraw:",amount,". Your balance is: ", balance)
                break
            else:
                balance -= amount
                print("\nWithdrawal succesful!. New balance is: ", balance)
                break

        # Exit
        elif option == "4":
            print("\nThank you for using our ATM\n")
            break
        else:
            print("Invalid choice. Select option(1-4)")
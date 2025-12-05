L = [1, 2, 3]

for i in L:
    try:
        username = input("Enter your username: ")
        pin = int(input("Enter your pin: "))

        if (username == "hdfc" and pin == 1234) or (username == "icici" and pin == 123456):
            print("Login success")
            print("Welcome to HDFC bank")

            while True:
                print("1. Credit\n2. Debit\n3. Forgot Password\n4. Mini Statement\n5. Exit")
                try:
                    ch = int(input("Enter your choice: "))

                    if ch == 1:
                        print("Your choice is Credit")
                        accno = int(input("Enter your account number: "))
                        amount = int(input("Enter your amount: "))
                        print(f"Account no {accno} credited with {amount}")
                        Pbalance = 50000
                        check = input("Do you want to check balance? (yes/no): ")
                        if check == "yes" or check == "Yes":
                            totalbalance = Pbalance + amount
                            print("Total balance is=", totalbalance)

                    elif ch == 2:
                        print("Your choice is Debit")
                        accno = int(input("Enter your account number: "))
                        amount = int(input("Enter your amount: "))
                        if amount > 50000:
                            print("Insufficient balance")
                        else:
                            print(f"Account no {accno} debited with {amount}")
                            Pbalance = 50000
                            check = input("Do you want to check balance? (yes/no): ")
                            if check == "yes" or check == "Yes":
                                totalbalance = Pbalance - amount
                                print("Total balance is=", totalbalance)

                    elif ch == 3:
                        print("Your choice is Forgot Password")
                        accno = int(input("Enter your account number: "))
                        pin = int(input("Enter new pin: "))
                        confirmpin = int(input("Confirm new pin: "))
                        if pin == confirmpin:
                            print("Pin changed successfully")
                        else:
                            print("Pin confirmation failed, try again.")

                    elif ch == 4:
                        print("Your choice is Mini Statement")
                        accno = int(input("Enter your account number: "))
                        print("\n1000 rs credited\n20000 rs debited\n100 rs credited\n1000000000 debited")

                    elif ch == 5:
                        print("Exiting... Thank you!")
                        break

                    else:
                        print("Invalid choice, please try again.")

                except ValueError:
                    print("Invalid input! Please enter numbers only.")

        else:
            print("Login failed")

    except ValueError:
        print("Invalid input! Please enter numbers only for pin.")

print("Check balance")

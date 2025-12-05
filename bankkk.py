# class BankAccount:
#     def __init__(self):
#         self.balance = 0
#         self.authenticated = False
#         self.username = "ashok"
#         self.password = "ashok123"
#
#     def login(self):
#         print("\n=== Bank Login ===")
#         attempts = 3
#         while attempts > 0:
#             username = input("Username: ")
#             password = input("Password: ")
#
#             if username == self.username and password == self.password:
#                 self.authenticated = True
#                 print("\nLogin successful!")
#                 return True
#             else:
#                 attempts -= 1
#                 print(f"\nInvalid credentials. {attempts} attempts remaining.")
#
#         print("\nToo many failed attempts. Please try again later.")
#         return False
#
#     def credit(self):
#         if not self.authenticated:
#             print("Please login first.")
#             return
#
#         try:
#             amount = float(input("Enter amount to deposit: "))
#             if amount <= 0:
#                 print("Amount must be positive.")
#                 return
#
#             self.balance += amount
#             print(f"\nSuccessfully deposited ${amount:.2f}")
#             self.check_balance()
#         except ValueError:
#             print("Invalid amount. Please enter a number.")
#
#     def debit(self):
#         if not self.authenticated:
#             print("Please login first.")
#             return
#
#         try:
#             amount = float(input("Enter amount to withdraw: "))
#             if amount <= 0:
#                 print("Amount must be positive.")
#                 return
#
#             if amount > self.balance:
#                 print("Insufficient funds.")
#                 return
#
#             self.balance -= amount
#             print(f"\nSuccessfully withdrew ${amount:.2f}")
#             self.check_balance()
#         except ValueError:
#             print("Invalid amount. Please enter a number.")
#
#     def check_balance(self):
#         if not self.authenticated:
#             print("Please login first.")
#             return
#
#         print(f"\nCurrent balance: ${self.balance:.2f}")
#
#     def logout(self):
#         self.authenticated = False
#         print("\nLogged out successfully.")
#
#
# def main():
#     account = BankAccount()
#
#     while True:
#         if not account.authenticated:
#             if not account.login():
#                 continue
#
#         print("\n=== Banking Menu ===")
#         print("1. Deposit")
#         print("2. Withdraw")
#         print("3. Check Balance")
#         print("4. Logout")
#         print("5. Exit")
#
#         choice = input("\nEnter your choice (1-5): ")
#
#         if choice == '1':
#             account.credit()
#         elif choice == '2':
#             account.debit()
#         elif choice == '3':
#             account.check_balance()
#         elif choice == '4':
#             account.logout()
#         elif choice == '5':
#             print("\nThank you for banking with us. Goodbye!")
#             break
#         else:
#             print("\nInvalid choice. Please try again.")
#
#
# if __name__ == "__main__":
#     main()
# check = str(input("Do you want to check balance "))
#             balance = 5000
#             balance += credit_amount
#             print("credit_amount=rupees", credit_amount)
#             print("Total balance=rupees", balance)


class Bank:
    def __init__(self):
        self.username = "ashok"
        self.password = "ashok123"



    def login(self):
        username = input("Username: ")
        password = input("Password: ")
        if username == self.username and password == self.password:
            print("Login successful!")
            return True
        else:
            print("Invalid username or password")

    def credit(self):

        print("Your option is credit")
        accno = int(input("Enter your account no: "))
        credit_amount = int(input("Enter your credit amount: "))
        print("Account number", accno, "is credited with", credit_amount)
        balance = 50000
        check = str(input("Do you want to check balance "))
        if check == "yes":
            Tbalance = credit_amount + balance
            print("credit_amount=rupees", credit_amount)
            print("Total balance=rupees", Tbalance)
        if check=="no":
            print("Thank You")

    def debit(self):

        print("Your option is debit")
        accno = int(input("Enter your account: "))
        debit_amount = int(input("Enter your debit amount: "))
        pbalance = 50000
        if (debit_amount  <= pbalance):
            print("amount debited successfully")
        else:
            print("insufficient balance")

        print("Account number", accno, "is debited with", debit_amount)

        check = str(input("Do you want to check balance "))
        if check == "yes":
            Tbalance =  pbalance-debit_amount 
            print("credit_amount=rupees",  debit_amount)
            print("Total balance=rupees", Tbalance)
        if check=="no":
            print("Thank You")


    def forgotpassword(self):
        print("Your option is forgot password")

    def ministatement(self):
        print("Your option is ministatement")


def main():
    account = Bank()
    if not account.login():
        return

    while True:
        print("\nBanking Options:")
        print("1. Credit")
        print("2. Debit")
        print("3. Forgot Password")
        print("4. Mini Statement")

        choice = input("Enter your choice: ")

        if choice == '1':
            account.credit()
        elif choice == '2':
            account.debit()
        elif choice == '3':
            account.forgotpassword()
        elif choice == '4':
            account.ministatement()
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
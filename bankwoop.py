class test:

    def credit(self):
        self.Prevbal = 500000
        print("your choice is credit")
        accno = int(input("enter your accoutno="))
        amount = int(input("enter your amount="))
        print("Account number", accno, "is credited with", amount)
        a = input("Do you want to check your baalnce?=")
        if a == "yes":
            totalbal = self.Prevbal + amount
            print("your current balance is", totalbal)
        if amount > 100000:
            print("cibil is 800")
        elif amount < 50000:
            print("cibil is 650")
        elif amount > 50000 and amount < 100000:
            print("cibil is 750")

    def debit(self):
        self.Prevbal = 500000
        print("your choice is debit")
        accno = int(input("enter your accoutno="))
        amount = int(input("enter your amount="))
        print("Account number", accno, "is debited with", amount)
        a = input("Do you want to check your baalnce?=")
        if a == "yes":
            totalbal = self.Prevbal - amount
            print("your current balance is", totalbal)

    def ministatment(self):
        print("your choice is mini statement")
        accno = int(input("Enter your account number="))
        print("100 dr"
              " 200 cr"
              " 300 dr  ")
    def forgotpassword(self):
        print("your choice is Forgot password ")
        accno = int(input("Enter your accountno="))
        pin = int(input("Enter your pin=="))
        confirmpin = int(input("Please confirm your pin="))
        if pin == confirmpin:
            print("Pin changed succesfully")
        else:
            print("Wrong pin entered")

class execute:
    def run(self):
        username = input("enter your username=")
        pin = int(input("enter your pin="))
        if username == "hdfc" and pin == 1234:
            print("Login success")
            print("Welcome to HDFC bank")
            for i in range(1, 101):
                print("1.Credit 2.Debit 3.Mini statement 4.Forgot password")
                choice = int(input("Enter your choice=="))

                if choice == 1:
                    t=test()
                    t.credit()

                elif choice == 2:
                    t = test()
                    t.debit()
                elif choice == 3:
                    t = test()
                    t.ministatment()
                elif choice == 4:
                    t=test()
                    t.forgotpassword()

e=execute()
e.run()
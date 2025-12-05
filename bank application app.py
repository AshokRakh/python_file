
L=[1,2]
for i in L:
    username = input("Enter your username=")
    pin = int(input("Enter your pin="))

    if username == "hdfc" and pin == 1234 or username == "icici" and pin == 12345:
        print("Login success")
        print("welcome to HDFC bank")
        k = [1, 2, 3,4]
        for i in k:
            print("1.credit 2.debit 3.forgot password 4.Mini statment")
            ch = int(input("Enter your choice=="))
            if ch == 1:
                print("your choice is credit")
                accno = int(input("enter your accountno="))
                if accno == 12345:
                    amount = int(input("enter your amount="))
                    print("Accountno", accno, "credited with", amount)
                    Pbalance = 50000
                    check = input("Do you want to check balance?")
                    if check == "yes":
                        totalbalance = Pbalance - amount
                        print("Total balance is=", totalbalance)
            elif ch==2:
                print("your choice is debit")

                accno = int(input("enter your accountno="))
                amount = int(input("enter your amount="))
                print("Accountno", accno, "debited with", amount)
                Pbalance = 50000
                check = input("Do you want to check balance?")
                if check == "yes":
                    totalbalance = Pbalance + amount
                    print("Total balance is=", totalbalance)
            elif ch == 3:
                print("your choice is forgot password")
                accno=int(input("enter your accoutnno="))
                pin=int(input("enter your pin="))
                confirmpin = int(input("conform your pin="))
                if pin==confirmpin:
                    print("pin changed suuccesfully")
            elif ch == 4:
                print("your choice is Mini statment")
                accno = int(input("enter your accoutnno="))
                print('''1000 rs cr
                20000 rs dr 
                100 rs cr
                1000000000 dr''')
    else:
        print("Login failed")


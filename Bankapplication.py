print("******* Bank Application ********")
L=[1,2,3]
for i in L:
           username=input("enter username")
           pin=int(input("enter your pin"))
           if username=="hdfc" and pin==1234 or username=="icici" and pin==12345:
               print("login success")
               print("welcome to hdfc bank")
               k=[1,2,3,4,5,6]
               for i in k:
                   print("1.credit 2.debit 3.forgot password 4.mini statement")
                   ch=int(input("enter your choice="))
                   if ch==1:
                       print("your choice is credit")
                       accountno=input("enter your accountno=")
                       amount=int(input("enter your amount="))
                       print("accountno", accountno, "is credited with", amount)
                       balance = 50000
                       check = input("Do you want to check balance?")
                       if check == "yes":
                           total_balance = balance + amount
                           print("Total balance is", total_balance)

                   elif ch==2:
                       print("your choice is debit")
                       accountno=int(input("enter your accountno="))
                       amount=int(input("enter your amount=="))
                       print("accountno",accountno,"is debited with",amount)
                       balance=50000
                       check=input("Do you want to check balance?")
                       if check=="yes":
                           total_balance=balance-amount
                           print("Total balance is = ",total_balance)

                   elif ch==3:
                       print("your choice is forgot password")
                       accountno=int(input("enter your accountno="))
                       pin=int(input("enter your pin"))
                       confirm_pin=int(input("confirm your pin="))
                       if pin==confirm_pin:
                           print("pin change successfully")

                   elif ch==4:
                       print("your choice is mini statement")
                       accountno=int(input("enter your accountno="))
                       print('''1000 rs cr
                             "2000 rs de"
                             "10000000 dr''')
else:
    print("login failed")

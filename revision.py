pbalance=40000
'''
username=input("enter username")
password=int(input("enter your password"))

while True:
    if username=="hdfc" and password==1234:
        print("login sucessfully")
        print("welcome to hdfc bank")
        print("1.credit 2.debit 4.ministatement 3.forgot password")
        aa=int(input("enter your choice"))
        if aa==1:
            print("your choice is credit")
            accnumber=int(input("enter your account number"))
            ammount=int(input("enter your ammount"))
            tbalance=pbalance+ammount
            print("your account number is",accnumber,"credited with rupes",ammount)
            balancecheck=input("do you want to check your balance ?")
            if balancecheck=="yes":
                print("your total balance is",tbalance)
            else:
                print("thanks")

        if aa==2:
            print("your choice is debit")
            accnumber = int(input("enter your account number"))
            ammount = int(input("enter your ammount"))
            tbalance = pbalance - ammount
            print("your account number is", accnumber, "debited with rupes", ammount)
            balancecheck = input("do you want to check your balance ?")
            if balancecheck == "yes":
                print("your total balance is", tbalance)
            else:
                print("thanks")

        if aa==3:
            print("your choice is forgot password")
            newpin1=int(input("enter your new pin"))
            newpin2=int(input("enter your new pin"))
            if newpin1==newpin2:
                print("change pin")
            else:
                print("wrong password")

        if aa==4:
            print("your choice is ministatement")
            print("your bank statement is",pbalance )


    else:
        print("login failed")




def credit():
    print("your choice is credit")
    accnumber = int(input("enter your account number"))
    ammount = int(input("enter your ammount"))
    tbalance = pbalance + ammount
    print("your account number is", accnumber, "credited with rupes", ammount)
    balancecheck = input("do you want to check your balance ?")
    if balancecheck == "yes":
        print("your total balance is", tbalance)
    else:
        print("thanks")

def debit():
    print("your choice is debit")
    accnumber = int(input("enter your account number"))
    ammount = int(input("enter your ammount"))
    tbalance = pbalance - ammount
    print("your account number is", accnumber, "debited with rupes", ammount)
    balancecheck = input("do you want to check your balance ?")
    if balancecheck == "yes":
        print("your total balance is", tbalance)
    else:
        print("thanks")

def forgotpassword():
    print("your choice is forgot password")
    newpin1 = int(input("enter your new pin"))
    newpin2 = int(input("enter your new pin"))
    if newpin1 == newpin2:
        print("change pin")
    else:
        print("wrong password")

def ministatement():
    print("your choice is ministatement")
    print("your bank statement is", pbalance)


username=input("enter username")
password=int(input("enter your password"))
if username=="hdfc" and password==1234:
        print("login sucessfully")
        print("welcome to hdfc bank")
        print("1.credit 2.debit 4.ministatement 3.forgot password")
        aa=int(input("enter your choice"))
        if aa==1:
            credit()
        if aa==2:
            debit()
        if aa==3:
            forgotpassword()
        if aa==4:
            ministatement()
else:
    print("login failed")

'''

L=[1,2,3,4,5,6,7]
for i in L:
           username=str(input("enter your username:"))
           pin=int(input("Enter your pin:"))
           product={"TV":0,"Mobile":0,"Computer":0,"Refrigerater":0}
           if ((username=="Raj" and pin==1234) or (username=="Ravi" and pin==1235) or (username=="Amar" and pin==1236)):
                 print("welcome to flipkart")
                 print("select your product:1.TV 2.Mobile 3.Computer 4.Refrigerator 5.Billing")
                 choice=int(input("Enter your choice:"))
                 if choice==1:
                              print("your choice is TV")
                              qty=int(input("Enter your qty:"))
                              cartopt=input("Do you want to add to cart Y/N:")
                              if cartopt=="Y":
                                              product["TV"]=qty
                                              print("product is added to cart")
                                              print(product)
                 if choice==2:
                              print("your choice is Mobile")
                              qty=int(input("Enter your qty:"))
                              cartopt=input("Do you want to add to cart Y/N:")
                              if cartopt=="Y":
                                              product["Mobile"]=qty
                                              print("product is add to cart")
                                              print(product)
                 if choice==3:
                              print("your choice is Computer")
                              qty=int(input("Enter your qty:"))
                              cartopt=input("Do you want to add to cart Y/N:")
                              if cartopt=="Y":
                                              product["Computer"]=qty
                                              print("product is add to cart")
                                              print(product)
                 if choice==4:
                              print("your choice is Refrigerater")
                              qty=int(input("Enter your qty:"))
                              cartopt=input("Do you want to add to cart Y/N:")
                              if cartopt=="Y":
                                              product["Refrigerater"]=qty
                                              print("product is add to cart")
                                              print(product)
                 if choice==5:
                              print("your choice is billing")
                              sum=(product["TV"]*10000)+(product["Mobile"]*5000)+(product["Computer"]*25000)+(product["Refrigerater"]*30000)
                              if sum>=50000:
                                            sum_final=sum*(5/100)
                                            print("your total amount with 5% discount is:",sum_final)
                              elif sum<=50000:
                                              print("please add one more product to get 5% discount")
                              else:
                                   print("your total amount is:",sum)
                 else:
                      print("Exit")



balance=50000
while(1):
    try:
        username=input("enter username")
        password=int(input("enter password"))
        if(username=="admin" and password==1234):
            print("login successful")
            while(1):
                try:
                    choice = int(input(" please choose operation 1 for credit 2 for debit 3 balance check"))
                    if(choice==1) :
                        amount=int(input("enter amount to credit"))
                        balance=balance+amount
                        print(amount,"credited successfully")
                    elif(choice==2) :
                        amount = int(input("enter amount to debit"))
                        if(amount<=balance) :
                            balance=balance-amount
                            print(amount,"debited successfully")
                        else:
                            print("choose a amount less than or equal to available balance",balance)
                    elif(choice==3):
                        print("your current account balance is",balance)
                    else:
                        print("incorrect choice")
                except:
                    print("error in the operations")
        else:
            print("incorrect username or password")
    except:
        print("error in operation")
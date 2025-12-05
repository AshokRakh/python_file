user_name=input("Enter your name=")
pin=int(input("enter your pin="))
d={"Mobile":0,"Laptop":0,"Monitor":0,"Mouse":0,"Billing":0}
if user_name=="raj" and pin==1234:
    L=[1,2,3,4,5,6,7,8]
    print("Welcome To Flipkart")
    for i in range(1,11):
        print("1.Mobile 2.Laptop 3.Monitor 4.Mouse 5.Billing")
        ch=int(input("Enter your choice="))
        if ch==1:
            print("Your Choice is Mobile")
            quantity=int(input("Enter your Quantity="))
            addtocart=input("Do you want to add to cart?=")
            if addtocart=="yes":
                d.update(Mobile=quantity)
            else:
                quantity=int(input("Please reenter your quantity="))
                addtocart=input("Do you want to add to cart?=")
                d.update(Mobile=quantity)

        if ch==2:
            print("Your choice is Laptop")
            quantity=int(input("enter your quantity="))
            addtocart=input("Do you want to add to cart=")
            if addtocart=="yes":
                d.update(Laptop=quantity)
            else:
                quantity=int(input("please reenter your quantity="))
                addtocart=input("Do you want to add to cart=")
                d.update(Laptop=quantity)

        if ch==3:
            print("Your choice is Monitor")
            quantity=int(input("Enter your quantity"))
            addtocart=input("Do you want add to cart=")
            if addtocart=="yes":
                d.update(Monitor=quantity)
            else:
                quantity=int(input("Please Reenter your quantity="))
                addtocart=input("Do you want to add to cart=")
                d.update(Monitor=quantity)

        if ch==4:
            print("your choice is Mouse")
            quantity=int(input("Enter your Quantity"))
            addtocart=input("Do you want to add to cart=")
            if addtocart=="yes":
                d.update(Mouse=quantity)
            else:
                quantity=int(input("Please Reenter your quantity="))
                addtocart=input("Do you want to add to cart=")
                d.update(Mouse=quantity)

        if ch==5:
            if d["Mobile"]>=5 or d["laptop"]>=5 or d["Monitor"]>=5 or d["Mouse"]>=5:
                discount=d["Mobile"] * 10000 + d["Laptop"] * 30000 + d["Monitor"] * 15000 +d["Mouse"] * 400
                print("Your total discounted bill is=",discount*0.9)
            else:
                print("your billing is=",d["Mobile"]*10000+d["Laptop"]*20000+d["Monitor"]*200+d["Mouse"]*10000)
            print(d)

else:
    print("Login Failed!!")
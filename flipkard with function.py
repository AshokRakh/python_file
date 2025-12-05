d={"Mobile":0,"Laptop":0,"Mouse":0,"Monitor":0}
def Mobile():
    print("Your choice is Mobile")
    quantity = int(input("Enter your quantity="))
    addtocart = input("Do you want to add to cart?=")
    if addtocart == "yes":
        d.update(Mobile=quantity)
    else:
        quantity = int(input("Please Reenter your quantity="))
        addtocart = input("Do you want to add to cart?=")
        d.update(Mobile=quantity)

# print(d)
def Laptop():
    print("Your choice is Laptop")
    quantity = int(input("Enter your quantity="))
    addtocart = input("Do you want to add to cart?=")
    if addtocart == "yes":
        d.update(Laptop=quantity)
    else:
        quantity = int(input("Please Reenter your quantity="))
        addtocart = input("Do you want to add to cart?=")
        d.update(Laptop=quantity)

# print(d)
def Monitor():
    print("Your choice is Monitor")
    quantity = int(input("Enter your quantity="))
    addtocart = input("Do you want to add to cart?=")
    if addtocart == "yes":
        d.update(Monitor=quantity)
    else:
        quantity = int(input("Please Reenter your quantity="))
        addtocart = input("Do you want to add to cart?=")
        d.update(Monitor=quantity)

# print(d)

def Mouse():
    print("Your choice is Mouse")
    quantity = int(input("Enter your quantity="))
    addtocart = input("Do you want to add to cart?=")
    if addtocart == "yes":
        d.update(Mouse=quantity)
    else:
        quantity = int(input("Please Reenter your quantity="))
        addtocart = input("Do you want to add to cart?=")
        d.update(Mouse=quantity)
def billing():
    if d['Mobile'] >= 5 or d['Laptop'] >= 5 or d['Monitor'] >= 5 or d['Mouse'] >= 5:
        discount = d["Mobile"] * 10000 + d["Laptop"] * 30000 + d["Monitor"] * 15000 + d["Mouse"] * 400
        print('total bill discount=', discount * 0.95)
    else:
        print("Your total bill is=",
              d["Mobile"] * 10000 + d["Laptop"] * 30000 + d["Monitor"] * 15000 + d["Mouse"] * 400)


a=[1]
for i in a:
    username=input("enter your username=")
    pin=int(input("enter your pin="))

    if username=="ashok" and pin==1234:
        print("Welcome to Flipkart")
        aa = [1, 2, 3, 4]
        for i in aa:
            #d = {"Mobile": 0, "Laptop": 0, "Mouse": 0, "Monitor": 0}
            print('1.mobile 2.Laptop 3.Mouse 4.monitor 5.billing')
            ch=int(input('enter your choice='))

            if ch ==1:
                Mobile()
            elif ch == 2:
                Laptop()
            elif ch == 3:
                Mouse()
            elif ch == 4:
                Monitor()
            elif ch == 5:
                billing()
                break
            print(d)



    else:
        print('login failed')
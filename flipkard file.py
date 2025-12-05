
a=[1,2]
for i in a:
    username=input("enter your username=")
    pin=int(input("enter your pin="))
    d={"Mobile":0,"Laptop":0,"Mouse":0,"Billing":0}
    if username=="ashok" and pin==1234:
        print("Welcome to Flipkart")

        qq=[1,2,3,4]
        for i in qq:
            print("1.Mobile 2.Laptop 3.Monitor 4.Mouse 5.Billing")
            ch=int(input("Enter your choice="))
            if ch==1:
                    print("Your choice is Mobile")
                    quantity=int(input("Enter your quantity="))
                    addtocart=input("Do you want to add to cart?=")
                    if addtocart=="yes":
                                        d.update(Mobile=quantity)
                    else:
                        quantity = int(input("Please Reenter your quantity="))
                        addtocart = input("Do you want to add to cart?=")
                        d.update(Mobile=quantity)

            #print(d)
            if ch==2:
                      print("Your choice is Laptop")
                      quantity=int(input("Enter your quantity="))
                      addtocart=input("Do you want to add to cart?=")
                      if addtocart=="yes":
                                          d.update(Laptop=quantity)
                      else:
                          quantity = int(input("Please Reenter your quantity="))
                          addtocart = input("Do you want to add to cart?=")
                          d.update(Laptop=quantity)

            #print(d)

            if ch == 3:
                 print("Your choice is Monitor")
                 quantity = int(input("Enter your quantity="))
                 addtocart = input("Do you want to add to cart?=")
                 if addtocart == "yes":
                     d.update(Monitor=quantity)
                 else:
                     quantity = int(input("Please Reenter your quantity="))
                     addtocart = input("Do you want to add to cart?=")
                     d.update(Monitor=quantity)

            #print(d)

            if ch == 4:
                 print("Your choice is Mouse")
                 quantity = int(input("Enter your quantity="))
                 addtocart = input("Do you want to add to cart?=")
                 if addtocart == "yes":
                     d.update(Mouse=quantity)
                 else:
                     quantity = int(input("Please Reenter your quantity="))
                     addtocart = input("Do you want to add to cart?=")
                     d.update(Mouse=quantity)
            elif ch == 5:
                    print("Your total bill is=", d["Mobile"] * 10000 + d["Laptop"] * 30000 + d["Monitor"] * 15000, d["Mouse"] * 400)
                    break
            print(d)
    else:
        print("Login failed")
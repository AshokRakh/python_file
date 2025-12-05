class Ecommerse:
    def __init__(self,username,passw,d):
        self.username = username
        self.password = passw
        self.d = d

    def Mobile(self):
            print("Your Choice is Mobile")
            quantity=int(input("Enter your Quantity="))
            addtocart=input("Do you want to add to cart?=")
            if addtocart=="yes":
                self.d.update(Mobile=quantity)
            else:
                quantity=int(input("Please reenter your quantity="))
                self.d.update(Mobile=quantity)
            print(self.d)

    def Laptop(self):
        print("Your choice is Laptop")
        quantity=int(input("enter your quantity="))
        addtocart=input("Do you want to add to cart=")
        if addtocart=="yes":
            self.d.update(Laptop=quantity)
        else:
            quantity=int(input("please reenter your quantity="))
            self.d.update(Laptop=quantity)
        print(self.d)

    def Monitor(self):
        print("Your choice is Monitor")
        quantity=int(input("Enter your quantity"))
        addtocart=input("Do you want add to cart=")
        if addtocart=="yes":
            self.d.update(Monitor=quantity)
        else:
            quantity=int(input("Please Reenter your quantity="))
            self.d.update(Monitor=quantity)
        print(self.d)

    def Billing(self):
        if self.d["Mobile"] >= 5 or self.d["laptop"] >= 5 or self.d["Monitor"] >= 5 :
            discount=self.d["Mobile"] * 10000 + self.d["Laptop"] * 30000 + self.d["Monitor"] * 15000
            print("Your total discounted bill is=",discount*0.10)
        else:
            print("your billing is=",self.d["Mobile"]*10000+self.d["Laptop"]*20000+self.d["Monitor"]*200)
        print(self.d)
d={"Mobile":0,"Laptop":0,"Monitor":0,"Billing":0}
eco = Ecommerse("ashok",1234,d)


while True :
    uname = input("please enter username")
    pword = int(input("please enter password"))

    if (uname == eco.username and pword == eco.password) :
        print("Login successful")
        while True :
            a = int(input(" your choice is 1.Mobile 2.Laptop 3.Monitor 4.Billing"))

            if a == 1 :
                eco.Mobile()
            elif a == 2 :
                eco.Laptop()
            elif a == 3 :
                eco.Monitor()
            elif a == 4:
                eco.Billing()

            else :
                    print("Invalid choice")
    else :
        print("Logi failed")

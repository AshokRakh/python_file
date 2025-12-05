username=(input('enter your username'))
password=int(input('enter your password'))
pbalance=40000
if username=='hdfc' and password==1234 or username=='sbi' and password==12345:
    print('login success')



    print('selct your choice')
    print('1.credit,2.debit,3.forgate password,4.mini statement')
    chh=(int(input('enter your choice=')))
    if chh==1:
        print('your choice is credit')
        accountno=int(input('enter your account no='))
        ammount=int(input('enter your ammount='))
        print('account no',accountno,' credited with',ammount )
        check=input('do you want to check balance?')
        #pbalance=40000
        if check=='yes':
            totalbalance=pbalance+ammount
            print('account balance is ',totalbalance)
        elif check=='no':
            print('thanks ')
    elif chh==2:
        print('your choice is debit=')
        accountno = int(input('enter your account no='))
        ammount = int(input('enter your ammount='))
        print('account no', accountno, ' debited with', ammount)
        check = input('do you want to check balance?')
        #pbalance = 40000
        if check == 'yes':
            totalbalance = pbalance - ammount
            print('account balance is ', totalbalance)
        elif check == 'no':
            print('thanks ')

    elif chh==3:
        print('your choice is forgate password=')
    elif chh==4:
        print('your choice is mini statement=')


else:
    print('login failed')

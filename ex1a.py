a=float(input("Enter the amount in ur account:"))
print(">>>>>>>>>MENU>>>>>>>>>")
print("WITHDRAW -type 1")
print("DEPOSIT-type 2")
print("EXIT -type 3")
print(">>>>>>>>>>>>>>>>>>>>>>>")
choice=int(input())

if(choice==1):
   w=float(input("Enter the amount to be withdrawn:"))
   if(a-w>=1000 and w>=1000):
      print("TOTAL AMOUNT AFTER WITHDRAWING:",a-w,"$")
   elif(w>=a):
      print("NOT ENOUGH BALANCE")
   elif(w<=1000):
      print("CANT WITHDRAW LESS THAN 1000")
elif(choice==2):
   d=float(input("ENTER THE AMOUNT TO BE DEPOSITED:"))
   if(d<1000):
      print("CANT DEPOSIT LESS THAN 1000,sorry!")
   else:
      print("TOTAL AMOUNT AFTER DEPOSIT:",a+d,"$")
elif(choice==3):
   print("THANK YOU! COME AGAIN")
else:
   print("INVALID CHOICE")
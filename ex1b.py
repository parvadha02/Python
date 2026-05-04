s=int(input("ENTER THE SALARY :"))
d=int(input("ENTER THE TOTAL DAYS OFF:"))
if(s>=0):
 if(d<=2 and d>=0):
   print("NO DEDUCTION ! YAY !")
   print("FINAL SALARY",s)
 else:
   print("DEDUCING SALARY :(")
   print("FINAL SALARY:",(s-(d-2)*500))
else:
   print("ENTER VALID SALARY ! ")
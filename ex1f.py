a=float(input("Enter the coefficient of x^2:"))
b=float(input("Enter the coefficient of x:"))
c=float(input("Enter constant:"))
d=(b*b)-(4*a*c)
if d>0:
    r1=(-b+(d**0.5))/(2*a)
    r2=(-b-(d**0.5))/(2*a)
    print("Roots are real and distinct")
    print(r1,r2)
elif d==0:
    r1=(-b)/(2*a)
    print("Roots are equal")
    print(r1,r1)
else:
    print("Roots are complex")
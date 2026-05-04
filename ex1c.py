n=int(input("Enter n:"))
if n<=0:
    print("INVALID INPUT!")
else:
    for i in range(1,n+1):
        ch=chr(64+i)
        for j in range(i):
              print(ch,end=" ")
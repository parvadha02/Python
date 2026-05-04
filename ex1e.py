t=input("Enter temperature :").lower()
h=input("Enter humidity:").lower()
if t=="warm":
    if h=='dry':
        print("PLAY BASKETBALL")
    else:
        print("PLAY TENNIS")
else:
    if h=="dry":
        print("PLAY CRICKET")
    else:
        print("SWIM")
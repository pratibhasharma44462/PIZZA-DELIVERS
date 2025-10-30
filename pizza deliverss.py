# pizza delivery
print("Welcome to Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")
bill = 0
if "S"==size:
    bill=15
    if pepperoni == "Y":
        bill+=2
elif "M" == size:
    bill=20
    if pepperoni == "Y":
        bill+=3
elif "L" == size:
    bill = 25
    if pepperoni == "Y":
        bill+=3
else:
    print("wrong input")

if extra_cheese == "Y":
    bill+=1
print(f"Your total bill is: ${bill}.")
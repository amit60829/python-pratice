print("Welcome to Amit Pizza Deliveries!")
size = input("What size pizza you want ? S, M, or L: ")
pepperoni = input("Do you want pepperoni on your pizza ? Y or N :")
cheeze =  input("Do you want extra cheeze on  your pizza ? Y or N :")

bill = 0
if size == "S":
    bill += 10
elif size == "M":
    bill += 20
elif size == "L":
    bill += 30
else:
    print("Please enter valid options!")    

if pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill +=3

if cheeze == "Y"        :
    bill += 1

print(f"Your total bill  is : ${bill}.")
    
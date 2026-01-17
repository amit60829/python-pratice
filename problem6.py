a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a == b and a == c and b == c :
    print("All 3 numbers are same.")
else:    
    print(f"Highest number is {max(a,b,c)}")
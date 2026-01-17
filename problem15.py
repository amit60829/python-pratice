n = int(input("Enter a number: "))
factorial = 1

if n < 0:
    print("Factorial doesnt exist for negative number")
else:    
    for i in range(1,n+1):
        factorial *= i
    print(factorial)    
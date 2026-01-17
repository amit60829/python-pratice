'''for i in range(1,11,3):
    print(i)'''

def my_function():
    print("Hello Amit")
    print("This is your own defined function in python !")

m = int(input("Enter start number : "))    
n = int(input("Enter end number : ")) 
z = n + 1

if m < n:
    for i in range(m , z , +1):
        print(m)
        m +=1
else:
    print("Start number should be less than end number !")

my_function()
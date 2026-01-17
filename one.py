
'''rows = int(input("Enter the row size for the pattern: "))
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()   '''


for i in range(15 , 0 , -1):
    for j in range(1 , i + 1):
        print("*", end=" ")
    print()  

'''rows = int(input("Enter the row size for the pattern: "))
for i in range(rows, 0, -1):  # Outer loop for rows in reverse
    for j in range(1, i + 1):  # Inner loop for columns
        print("*", end=" ")   # Print star
    print()    '''
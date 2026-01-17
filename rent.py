rent = int(input("Enter your hostel/flat rent = "))
food = int(input("Enter the amount of food orderes = "))
electricity_spend = int(input("Enter the total of electricity spend = "))
charge_per_unit = int(input("Enter the charge per unit = "))
person = int(input("Enter the number of person living in room/flat = "))

total_bill = electricity_spend * charge_per_unit
output = (food + rent + total_bill) // person

print("Each person will pay = ",output)
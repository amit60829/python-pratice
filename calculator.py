print("Welcome to the tip calculator !")
bill = float(input("What was the total bill ? $"))
tip = int(input("What percentage tip would you like to give ? 10 12 15 "))
people = int(input("Enter th nulber of people to split the bill ?"))
bill_with_tip = tip / 100 * bill * bill
print(bill_with_tip)

total_bill = bill + bill_with_tip
bill_per_person = total_bill / people

print(f"Bill per person is : ${bill_per_person} ")


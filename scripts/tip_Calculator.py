# Tip calculator

print("Welcome to the tip calculator")

bill = float(input("How much was the total bill? "))
percentage = float(input("Enter the amount of percentage you will tip? "))
amount = (percentage / 100) * bill
people = int(input("How many people are spliting the bill? "))
total_Bill = amount + bill
per_Person_Bill = total_Bill / people
final_amount = round(per_Person_Bill, 2)

print(f"Each person should pay: {final_amount}")

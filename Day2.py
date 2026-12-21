name = "Marquis" #str(text)
age = 25 #int(whole number)
height = 5.9 #float(decimal number)
is_learning = True #boolean(True or False)

print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_learning, type(is_learning))

print(10/3, round(10/3, 2))
print(10//3)
print(10%3)

bill = float(input("Enter the bill amount: "))
tip_percentage = float(input("Enter the tip percentage: "))
people = int(input("Enter the number of people: "))
tip = bill* tip_percentage/100
total= bill + tip
per_person = total/people
print("Tip:", round(tip, 2))
print("Total:", round(total, 2))
print("per_person:", round(per_person, 2))
print(f"Each person pays: {per_person:.2f}")
print("Bill:" + str(bill))

print(f"{5*3} apples")


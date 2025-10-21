print("--- Movie Ticket Pricer ---")

category = ''
price = 0

age = int(input("Please enter your age: "))
if age <= 12:
    category = "Children"
    price = "$8"
elif age >= 65:
    category = "Senior"
    price = "$10"
else:
    category = "Adult"
    price = "$15"

print(f"You fall into the {category} category . ")
print(f"Your ticket price is: {price} ")



 
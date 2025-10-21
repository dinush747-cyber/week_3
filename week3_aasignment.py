print("=== Gym Class Registration System ===")
total = 0.0
class_level = ""

while True:
    class_level = input("Enter your class level: beginner, intermediate, or advanced: ")
    if class_level == "intermediate":
        price = 15.00
        total += price
    elif class_level == "beginner":
        price = 12.00
        total += price
    elif class_level == "done":
        break
    elif class_level == "advanced":
        price = 18.00
        total += price
    else:
        print("Invalid class level")    
    print(f"Price: ${price:.2f}")
    print(f"Current total: ${total:.2f}")

discount = 0.0
if total >= 60.00:
    discount = 10.00
final_total = total - discount 
print("\n--- Registration Summary ---")
print(f"Subtotal: ${total:.2f}")
print(f"Multi-Class Discount: -${discount}")
print(f"Final Total: ${final_total:.2f}")
print("Thank you for registering!")

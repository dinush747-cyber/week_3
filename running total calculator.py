 

total = 0

while True:
    user_input = input('enter a number or "done": ')

    if user_input == "done":
        break

    total = total + int(user_input)
    print(total)
   
    # When the user enters the word “done”, the loop should stop, and the program should print the final total.

    

print(f"Final total: {total} ")
   
    
   




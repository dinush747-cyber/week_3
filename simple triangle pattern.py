#Write a program that asks the user for an integer representing the height of a triangle. 

print("--- Triangle Pattern Printer ---")
triangle_height = int(input("Enter the desired height of the triangle: "))

#Then, use nested loops to print a right-angled triangle of that height using asterisks (*).     
for h in range(triangle_height):                                                                                                                                                                                                                                                              
   for j in range(h+1):
      print("*" , end="")

   print()   

 
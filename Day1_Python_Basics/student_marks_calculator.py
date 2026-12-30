name = input("Enter student name: ")

maths = float(input("Enter Maths marks: "))
science = float(input("Enter Science marks: "))
english = float(input("Enter English marks: "))

total = maths + science + english
average = total / 3

print("Student Name:", name)
print("Total Marks:", total)
print("Average Marks:", round(average, 2)) # round() does: it rounds a number to a specified number of decimal places.
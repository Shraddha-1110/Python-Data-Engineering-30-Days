student_name = input("Enter Student Name: ")

print("========== STUDENT RESULT ==========")

print("Student_Name:", student_name)

english_marks = int(input("Enter English Marks: "))
maths_marks = int(input("Enter Maths Marks: ")) 
science_marks = int(input("Enter Science Marks: "))

Total_marks = english_marks + maths_marks + science_marks

average_marks = Total_marks / 3

print("Total_Marks:", Total_marks)
print("Average_Marks:", round(average_marks, 2)) # round() does: it rounds a number to a specified number of decimal places.

if average_marks >= 40:
    print("Result: PASS")
else:
    print("Result: FAIL")

print("====================================")
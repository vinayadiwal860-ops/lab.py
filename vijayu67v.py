
print("===== STUDENT MARKS CALCULATOR =====")

name = input("Enter student name: ")

mark1 = float(input("Enter Subject 1 marks: "))
mark2 = float(input("Enter Subject 2 marks: "))
mark3 = float(input("Enter Subject 3 marks: "))
mark4 = float(input("Enter Subject 4 marks: "))
mark5 = float(input("Enter Subject 5 marks: "))

total = mark1 + mark2 + mark3 + mark4 + mark5
average = total / 5

print("\n===== RESULT =====")
print("Student Name:", name)
print("Total Marks:", total)
print("Average:", average)

if average >= 90:
    print("Grade: A+")
elif average >= 80:
    print("Grade: A")
elif average >= 70:
    print("Grade: B")
elif average >= 60:
    print("Grade: C")
elif average >= 35:
    print("Grade: D")
else:
    print("Grade: Fail")

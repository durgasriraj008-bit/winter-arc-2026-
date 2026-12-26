print("================================")
print("     STUDENT GRADE MANAGER")
print("================================")

name = input("Enter student name: ")

print("\nEnter marks for 5 subjects")

mark1 = float(input("Subject 1: "))
mark2 = float(input("Subject 2: "))
mark3 = float(input("Subject 3: "))
mark4 = float(input("Subject 4: "))
mark5 = float(input("Subject 5: "))

print("\nStudent Name:", name)
total = mark1 + mark2 + mark3 + mark4 + mark5

average = total / 5

print("\n========== RESULT ==========")
print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Average:", average)
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "Fail"

print("Grade:", grade)

name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")

s1 = float(input("Enter marks for Operating System: "))
s2 = float(input("Enter marks for Introduction to DBMS: "))
s3 = float(input("Enter marks for Computer Networks: "))
s4 = float(input("Enter marks for Software Engineering: "))
s5 = float(input("Enter marks for Web Technologies: "))

total = s1 + s2 + s3 + s4 + s5
percentage = (total / 500) * 100

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 33:
    grade = "D"
else:
    grade = "F (Fail)"

print("\n" + "="*30)
print(f"       STUDENT MARKSHEET      ")
print("="*30)
print(f"Name: {name}")
print(f"Roll No: {roll_no}")
print("-" * 30)
print(f"Total Marks: {total}/500")
print(f"Percentage:  {percentage:.2f}%")
print(f"Grade:       {grade}")
print("="*30)

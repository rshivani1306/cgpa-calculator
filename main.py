total = 0
n = int(input("Number of subjects: "))

for i in range(n):
    grade = float(input("Enter grade point: "))
    total += grade

cgpa = total / n
print("CGPA =", round(cgpa, 2))
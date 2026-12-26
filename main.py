# Part 1: input# Part 2: calculation
total = sum(marks)
average = total / 5

if average >= 90:
    grade = "O"
elif average >= 75:
    grade = "A"
elif average >= 50:
    grade = "B"
else:
    grade = "Fail"
name = input("Your name: ")
marks = []

for i in range(1, 6):
    marks.append(float(input(f"Marks for subject {i} (out of 100): ")))
# Part 3: result
print("Name:", name)
print("Total:", total)
print("Average:", average)
print("Grade:", grade)

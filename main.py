# Part 1: input
name = input("Your name: ")
marks = []

for i in range(1, 6):
    marks.append(float(input(f"Marks for subject {i} (out of 100): ")))

names = ["Ravi", "Sita", "Ram"]

marks = [
    [80, 90, 85],
    [90, 95, 90],
    [60, 70, 65]
]

totals = []

for i in range(len(names)):
    total = sum(marks[i])
    average = total / 3
    totals.append(total)

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 50:
        grade = "C"
    else:
        grade = "Fail"

    print(names[i])
    print("Total:", total)
    print("Average:", average)
    print("Grade:", grade)

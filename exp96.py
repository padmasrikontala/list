students = ["Ravi", "Sita", "Ram"]

attendance = [
    ["P", "P", "A", "P"],
    ["P", "A", "P", "P"],
    ["A", "P", "P", "A"]
]

for i in range(len(students)):
    present = attendance[i].count("P")
    total = len(attendance[i])

    percentage = (present / total) * 100

    print(students[i], "Attendance:", percentage, "%")
numbers = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
maximum = numbers[0]
current = numbers[0]
for num in numbers[1:]:
    current = max(num, current + num)
    maximum = max(maximum, current)
print("Maximum sum:", maximum)
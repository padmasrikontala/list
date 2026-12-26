numbers = [1, 2, 3, 4, 5, 6, 7, 8]
size = 3
result = []
for i in range(0, len(numbers), size):
    result.append(numbers[i:i + size])
print(result)
numbers = [1, 2, 3, 2, 4, 5, 6, 1]
longest = []
current = [numbers[0]]
for i in range(1, len(numbers)):
    if numbers[i] > numbers[i - 1]:
        current.append(numbers[i])
    else:
        if len(current) > len(longest):
            longest = current
        current = [numbers[i]]

if len(current) > len(longest):
    longest = current
print("Longest run:", longest)
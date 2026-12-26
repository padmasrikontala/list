numbers=[10,20,30,40,50]
k=2
k=k % len(numbers)
result=numbers[-k:] + numbers[:-k]
print(result)

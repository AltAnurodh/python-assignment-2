numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = []

for i in range(len(numbers)):
    if i % 2 == 0:  # Even index
        result.append(numbers[i])
    elif i > 1:  # Prime index check
        is_prime = True
        for j in range(2, i):
            if i % j == 0:
                is_prime = False
                break
        if is_prime:
            result.append(numbers[i])

print(result)

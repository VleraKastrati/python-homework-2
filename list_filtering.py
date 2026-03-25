# 5. List Filtering

numbers = [2, 4, 6, 7, 9, 12, 15]

filtered_numbers = list(filter(lambda x: x % 2 == 0 and x > 5, numbers))

print(filtered_numbers)

print()
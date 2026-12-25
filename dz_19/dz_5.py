array = [7, 12, 3, 8, 0, 11, -4]
count = 0

for i in range(len(array)):
    if array[i] % 2 == 0:
        count += 1

print(array)
print(f"Кол-во чётных: {count}")
import random

n = int(input("Введите число:"))

array = []

for _ in range(n):
    array.append(random.randint(-10,10))
print(array)
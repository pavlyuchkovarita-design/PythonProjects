n = int(input("Введите количество элементов: "))

numbers = []

for i in range(n):
    i = int(input(""))
    numbers.append(i)
print(numbers)

for i in range( n -1, -1, -1):
    print(numbers[i], end = " ")
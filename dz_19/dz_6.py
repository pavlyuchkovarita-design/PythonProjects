count = 0
prices = [150, 300, 450]
print(prices)

new_price_one = int(input("Цена нового товара: "))
price_second = int(input("Цена второго нового товара: "))
del_price = int(input("Цена удаленного товара: "))

prices.append(new_price_one)
prices.insert(1, price_second) 
prices.pop(del_price)
print(prices)

for _ in prices:
    count += 1
print(f"Количество товаров: {count}")
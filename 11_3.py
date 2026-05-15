import csv

filename = r"D:\Python\11\products.csv"

total = 0
items = []

with open(filename, encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    for row in reader:
        name = row["Продукт"]
        quantity = int(row["Количество"])
        price = int(row["Цена"])
        items.append((name, quantity, price))
        total += quantity * price

print("Нужно купить:")
for name, quantity, price in items:
    print(f"{name} - {quantity} шт. за {price} руб.")

print(f"\nИтоговая сумма: {total} руб.")

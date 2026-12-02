raw = input("Nhap danh sach san pham: ")

products = {}

items = raw.split(",")

for item in items:
    code, price, quantity = item.split(":")

    code = code.strip()
    price = int(price.strip())
    quantity = int(quantity.strip())

    products[code] = (price, quantity)

total_types = len(products)
total_quantity = 0
total_money = 0

for price, quantity in products.values():
    total_quantity += quantity
    total_money += price * quantity

print(
    f"SO LOAI: {total_types} | "
    f"TONG MON: {total_quantity} | "
    f"TONG TIEN: {total_money}"
)
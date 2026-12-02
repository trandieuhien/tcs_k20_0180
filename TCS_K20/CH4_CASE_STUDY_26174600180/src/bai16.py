raw = input("Nhap danh sach hang: ")

inventory = {}

items = raw.split(",")

for item in items:
    code, quantity = item.split(":")

    code = code.strip().upper()
    quantity = int(quantity.strip())

    inventory[code] = quantity

sell_code = input("Nhap ma hang ban: ").strip().upper()

sell_quantity = int(input("Nhap so luong ban: "))

if sell_code not in inventory:
    print("KHONG CO MA")

elif sell_quantity > inventory[sell_code]:
    print("KHONG DU HANG")

else:
    inventory[sell_code] -= sell_quantity

    print(f"MA: {sell_code} | CON LAI: {inventory[sell_code]}")
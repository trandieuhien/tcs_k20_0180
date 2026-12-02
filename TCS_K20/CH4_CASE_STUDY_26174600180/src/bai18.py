def count_attendance(records):
    result = {}

    for code, quantity in records:
        code = code.strip().upper()

        if code in result:
            result[code] += quantity
        else:
            result[code] = quantity

    return result


raw = input("Nhap danh sach diem danh: ")

records = []

items = raw.split(",")

for item in items:
    code, quantity = item.split(":")

    records.append((code.strip(), int(quantity.strip())))

attendance = count_attendance(records)

search_code = input("Nhap ma lop can tra: ").strip().upper()

if search_code in attendance:
    print(f"CO MAT: {attendance[search_code]}")
else:
    print("KHONG CO LOP")
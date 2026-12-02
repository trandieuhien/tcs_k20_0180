raw = input("Nhap danh sach mon hoc: ")

subjects = {}

items = raw.split(",")

for item in items:
    name, score = item.split(":")

    name = name.strip().lower()
    score = float(score.strip())

    subjects[name] = score

search_name = input("Nhap ten mon can tra: ").strip().lower()

result = subjects.get(search_name)

if result is None:
    print("KHONG CO MON HOC")
else:
    print(f"DIEM: {result:.1f}")
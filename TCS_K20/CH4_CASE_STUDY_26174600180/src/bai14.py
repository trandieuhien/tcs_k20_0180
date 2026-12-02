raw = input("Nhap danh sach mon hoc: ")

subjects = {}

items = raw.split(",")

for item in items:
    name, score = item.split(":")

    name = name.strip().lower()
    score = float(score.strip())

    subjects[name] = score

search_name = input("Nhap mon can sua: ").strip().lower()

new_score = float(input("Nhap diem moi: "))

if search_name in subjects:
    old_score = subjects[search_name]

    subjects[search_name] = new_score

    print(f"DIEM CU: {old_score:.1f} | DIEM MOI: {new_score:.1f}")
else:
    print("KHONG CO MON HOC")
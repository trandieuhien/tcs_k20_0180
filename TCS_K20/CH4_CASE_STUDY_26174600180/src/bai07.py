raw = input("Nhap danh sach ten: ")

names = raw.split(",")

result = []
seen = set()

for name in names:
    name = name.strip()

    if name != "" and name.lower() not in seen:
        result.append(name)
        seen.add(name.lower())

if len(result) == 0:
    print("DANH SACH RONG")
else:
    print(f"SO TEN: {len(result)}")
    print("TEN: " + ",".join(result))
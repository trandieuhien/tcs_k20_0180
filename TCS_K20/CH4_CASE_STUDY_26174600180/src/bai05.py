raw = input("Nhap diem: ")

scores = [float(x.strip()) for x in raw.split(",")]

result = []

for score in scores:
    if score >= 8.0:
        result.append(score)

if len(result) == 0:
    print("KHONG CO")
else:
    print(f"SO DIEM: {len(result)}")

    diem = ",".join(f"{x:.1f}" for x in result)

    print(f"DIEM: {diem}")
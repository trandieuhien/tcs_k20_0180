def is_eligible(score):
    return score >= 8.0


raw = input("Nhap danh sach sinh vien: ")

students = []

items = raw.split(",")

for item in items:
    ma_sv, score = item.split(":")

    student = {
        "id": ma_sv.strip(),
        "score": float(score.strip())
    }

    students.append(student)

result = []

for student in students:
    if is_eligible(student["score"]):
        result.append(student["id"])

if len(result) == 0:
    print("KHONG CO")
else:
    print(f"SO SV: {len(result)}")
    print("MA SV: " + ",".join(result))
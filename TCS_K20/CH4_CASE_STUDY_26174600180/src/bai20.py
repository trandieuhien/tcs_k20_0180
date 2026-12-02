def summarize(students):
    total_students = len(students)

    passed = 0
    total_score = 0

    for student in students:
        score = student["score"]

        total_score += score

        if score >= 5:
            passed += 1

    average = total_score / total_students

    return total_students, passed, average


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

n, passed, average = summarize(students)

print(f"SO SV: {n} | DAT: {passed} | TB: {average:.2f}")
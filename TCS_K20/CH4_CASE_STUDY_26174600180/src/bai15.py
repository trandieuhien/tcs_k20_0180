def analyze_subjects(subjects):
    highest_name = None
    highest_score = None

    total = 0

    for name, score in subjects.items():
        total += score

        if highest_score is None or score > highest_score:
            highest_score = score
            highest_name = name

    average = total / len(subjects)

    return highest_name, highest_score, average


raw = input("Nhap danh sach mon hoc: ")

subjects = {}

items = raw.split(",")

for item in items:
    name, score = item.split(":")

    name = name.strip().lower()
    score = float(score.strip())

    subjects[name] = score

name, highest, average = analyze_subjects(subjects)

print(f"MON CAO NHAT: {name} | DIEM: {highest:.2f}")
print(f"TB: {average:.2f}")
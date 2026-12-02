raw = input("Nhap diem: ")

scores = [int(x.strip()) for x in raw.split(",")]

n = len(scores)

for i in range(n):
    for j in range(0, n - i - 1):
        if scores[j] < scores[j + 1]:
            scores[j], scores[j + 1] = scores[j + 1], scores[j]

print(",".join(str(x) for x in scores))
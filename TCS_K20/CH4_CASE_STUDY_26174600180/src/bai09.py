raw = input("Nhap danh sach diem: ")

scores = [int(x.strip()) for x in raw.split(",")]

i = int(input("Nhap vi tri: "))
new_score = int(input("Nhap diem moi: "))

if 0 <= i < len(scores):
    scores[i] = new_score

    print(",".join(str(x) for x in scores))
else:
    print("VI TRI KHONG HOP LE")
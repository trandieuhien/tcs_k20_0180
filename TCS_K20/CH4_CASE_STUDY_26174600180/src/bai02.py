raw = input("Nhap danh sach tu khoa: ")

words = raw.split(",")

result = []

for word in words:
    word = word.strip().lower()

    if word != "":
        result.append(word)

if len(result) == 0:
    print("DANH SACH RONG")
else:
    print(f"SO LUONG: {len(result)}")
    print("DANH SACH: " + " | ".join(result))
raw = input("Nhap thong tin: ")

data = raw.split(";")

if len(data) != 3:
    print("SAI CAU TRUC")
else:
    ma_sv = data[0].strip().upper()
    ho_ten = data[1].strip().upper()
    lop = data[2].strip().upper()

    print(f"{ma_sv} | {ho_ten} | {lop}")
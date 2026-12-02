raw = input("Nhap danh sach trai cay: ")

fruits = [x.strip().lower() for x in raw.split(",")]

fruit_types = ["apple", "banana", "orange", "mango"]

for fruit in fruit_types:
    count = fruits.count(fruit)

    print(f"{fruit}: {count}")
def merge_scores(group1, group2):
    result = group1 + group2

    return result


raw1 = input("Nhap nhom 1: ")
raw2 = input("Nhap nhom 2: ")

group1 = [int(x.strip()) for x in raw1.split(",")]
group2 = [int(x.strip()) for x in raw2.split(",")]

result = merge_scores(group1, group2)

print(f"SO LUONG: {len(result)}")
print("DIEM: " + ",".join(str(x) for x in result))
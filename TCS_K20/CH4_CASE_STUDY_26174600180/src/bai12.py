def summarize_quantities(quantities):
    total = sum(quantities)

    count = 0

    for quantity in quantities:
        if quantity > 0:
            count += 1

    maximum = max(quantities)

    return total, count, maximum


raw = input("Nhap so luong: ")

quantities = [int(x.strip()) for x in raw.split(",")]

total, count, maximum = summarize_quantities(quantities)

print(f"TONG: {total} | LOAI CO HANG: {count} | MAX: {maximum}")
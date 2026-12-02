def analyze_scores(scores):
    n = len(scores)
    min_score = min(scores)
    max_score = max(scores)
    avg = sum(scores) / n

    return n, min_score, max_score, avg


raw = input("Nhap diem: ")

scores = [float(x.strip()) for x in raw.split(",")]

n, min_score, max_score, avg = analyze_scores(scores)

print(f"N: {n} | MIN: {min_score:.2f} | MAX: {max_score:.2f} | TB: {avg:.2f}")
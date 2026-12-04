scores = [7.5, 8.0, 6.5, 9.0, 5.5, 8.5, 7.0, 9.5]

avg_score = sum(scores) / len(scores)
max_score = max(scores)
min_score = min(scores)
sorted_scores = sorted(scores)
count_ge_8 = sum(1 for s in scores if s >= 8)
scores_ge_7 = [s for s in scores if s >= 7]

print(f"Diem trung binh: {avg_score:.2f}")
print(f"Diem cao nhat: {max_score}, thap nhat: {min_score}")
print(f"Danh sach tang dan: {sorted_scores}")
print(f"So diem tu 8 tro len: {count_ge_8}")
print(f"Cac diem >= 7: {scores_ge_7}")
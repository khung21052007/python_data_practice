numbers = [1, 2, 2, 3, 1, 4, 2, 5, 3, 1]

counts = {}
for num in numbers:
    counts[num] = counts.get(num, 0) + 1

max_freq = max(counts.values())
most_frequent = [k for k, v in counts.items() if v == max_freq]

print("So lan xuat hien:", counts)
print(f"Phan tu xuat hien nhieu nhat ({max_freq} lan): {most_frequent}")
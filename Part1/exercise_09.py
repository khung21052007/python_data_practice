students = [
    {"name": "Hung", "score": 8.5},
    {"name": "Dai", "score": 7.0},
    {"name": "Hoang", "score": 9.2},
    {"name": "Ton", "score": 6.8},
    {"name": "Hihi", "score": 8.0},
]

print("Danh sach sinh vien:")
for s in students:
    print(f"  - {s['name']}: {s['score']}")
top_student = max(students, key=lambda s: s["score"])
print(f"\nSinh vien diem cao nhat: {top_student['name']} ({top_student['score']})")
class_avg = sum(s["score"] for s in students) / len(students)
print(f"Diem trung binh ca lop: {class_avg:.2f}")
good_students = [s for s in students if s["score"] >= 8]
print("\nSinh vien co diem tu 8 tro len:")
for s in good_students:
    print(f"  - {s['name']}: {s['score']}")
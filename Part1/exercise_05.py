student = {
    "name": "Dai",
    "age": 20,
    "scores": [8.0, 7.5, 9.0]
}
def get_average_score(student_dict):
    scores = student_dict.get("scores", [])
    return sum(scores) / len(scores) if scores else 0.0
print(f"Ten sinh vien: {student['name']}")

print(f"Diem trung binh: {get_average_score(student):.2f}")
student["major"] = "Data Science"
student["age"] = 21
print("Thong tin sau cap nhat:", student)
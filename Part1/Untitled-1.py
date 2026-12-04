name = "Nguyen Van A"
age = 20
height = 1.72  # mét
weight = 65.5  # kg

print(f"Tên: {name} - Kiểu: {type(name)}")
print(f"Tuổi: {age} - Kiểu: {type(age)}")
print(f"Chiều cao: {height} m - Kiểu: {type(height)}")
print(f"Cân nặng: {weight} kg - Kiểu: {type(weight)}")

bmi = weight / (height ** 2)
print(f"Chỉ số BMI: {bmi:.2f}")
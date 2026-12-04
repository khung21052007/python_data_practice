def classify_score(score):
    if score < 0 or score > 10:
        return "Diem khong hop le (phai nam trong khoang tu 0 den 10)"
    if score >= 8:
        return "Gioi"
    elif score >= 6.5:
        return "Kha"
    elif score >= 5:
        return "Trung binh"
    else:
        return "Yeu"

print("Kiem thu gia tri bien:")
for test_score in [0, 5, 6.5, 8, 10, -1, 10.5]:
    print(f"  Diem {test_score}: {classify_score(test_score)}")

try:
    user_score = float(input("\nNhap diem (0 - 10): "))
    print(f"Xep loai: {classify_score(user_score)}")
except ValueError:
    print("Vui long nhap mot so hop le.")
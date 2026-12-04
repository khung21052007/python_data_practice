def add_student(students):
    student_id = input("Nhap ma sinh vien: ").strip()
    if any(s["id"] == student_id for s in students):
        print("Loi: Ma sinh vien da ton tai!")
        return

    name = input("Nhap ho ten: ").strip()
    try:
        gpa = float(input("Nhap diem trung binh: "))
    except ValueError:
        print("Loi: Diem trung binh phai la so.")
        return

    students.append({"id": student_id, "name": name, "gpa": gpa})
    print("Da them sinh vien thanh cong.")


def delete_student(students):
    student_id = input("Nhap ma sinh vien can xoa: ").strip()
    for i, s in enumerate(students):
        if s["id"] == student_id:
            students.pop(i)
            print(f"Da xoa sinh vien co ma {student_id}.")
            return
    print("Khong tim thay ma sinh vien nay.")


def search_student(students):
    keyword = input("Nhap ten can tim: ").strip().lower()
    results = [s for s in students if keyword in s["name"].lower()]
    if not results:
        print("Khong tim thay sinh vien phu hop.")
    else:
        display_students(results)


def display_students(students):
    if not students:
        print("Danh sach sinh vien dang trong.")
        return
    print(f"\n{'Ma SV':<10} {'Ho ten':<25} {'Diem TB':>8}")
    print("-" * 45)
    for s in students:
        print(f"{s['id']:<10} {s['name']:<25} {s['gpa']:>8.2f}")


def main():
    students = []
    while True:
        print("\n=== QUAN LY SINH VIEN ===")
        print("1. Them sinh vien")
        print("2. Xoa sinh vien")
        print("3. Tim kiem theo ten")
        print("4. Hien thi danh sach")
        print("0. Thoat")

        choice = input("Chon chuc nang: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            delete_student(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_students(students)
        elif choice == "0":
            print("Ket thuc chuong trinh.")
            break
        else:
            print("Lua chon khong hop le.")


if __name__ == "__main__":
    main()

print("Cac so tu 1 den 100:")
for i in range(1, 101):
    print(i, end=" ")
print("\n")
total = sum(range(1, 101))
print(f"Tong tu 1 den 100: {total}")

even_total = sum(i for i in range(1, 101) if i % 2 == 0)
print(f"Tong cac so chan tu 1 den 100: {even_total}")
n = int(input("\nNhap so nguyen n de in bang cuu chuong: "))
print(f"Bang cuu chuong cua {n}:")
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("A + B =\n", A + B)
print("A - B =\n", A - B)
print("Nhan tung phan tu (A * B) =\n", A * B)
print("Nhan ma tran (A @ B) =\n", A @ B)
print("Chuyen vi cua A (A.T) =\n", A.T)
print(f"Dinh thuc cua A = {np.linalg.det(A):.2f}")
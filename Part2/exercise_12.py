import numpy as np
A = np.arange(1, 26).reshape(5, 5)
print("Ma tran A:\n", A)
print("\nPhan tu hang 2, cot 3:", A[1, 2])
print("Toan bo hang 3:", A[2, :])
print("Toan bo cot 2:", A[:, 1])
print("Ma tran con 3x3 goc tren trai:\n", A[:3, :3])
print("Cac phan tu chan:", A[A % 2 == 0])
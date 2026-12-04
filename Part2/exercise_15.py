import numpy as np

np.random.seed(42) 

data = np.random.uniform(0, 100, size=1000)

print(f"Trung binh: {np.mean(data):.2f}")
print(f"Phuong sai: {np.var(data):.2f}")
print(f"So luong gia tri > 50: {np.sum(data > 50)}")

top_10 = np.sort(data)[-10:][::-1]
print("10 gia tri lon nhat:", np.round(top_10, 2))

matrix_100x100 = np.random.rand(100, 100)
print("Kich thuoc ma tran ngau nhien:", matrix_100x100.shape)
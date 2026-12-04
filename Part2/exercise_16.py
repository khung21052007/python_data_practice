import numpy as np

A = np.arange(1, 13).reshape(3, 4)
b = np.array([10, 20, 30, 40])      
c = np.array([100, 200, 300])       

print("Ma tran A (3x4):\n", A)

print("\nA + b (cong theo hang):\n", A + b)

print("\nA + c[:, np.newaxis] (cong theo cot):\n", A + c[:, np.newaxis])
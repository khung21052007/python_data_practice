import numpy as np

arr_1_20 = np.arange(1, 21)
zeros_3x3 = np.zeros((3, 3))
ones_4x4 = np.ones((4, 4))
even_2_50 = np.arange(2, 51, 2)

arrays = {
    "arr_1_20": arr_1_20,
    "zeros_3x3": zeros_3x3,
    "ones_4x4": ones_4x4,
    "even_2_50": even_2_50,
}

for name, arr in arrays.items():
    print(f"--- {name} ---")
    print(arr)
    print(f"shape={arr.shape}, size={arr.size}, ndim={arr.ndim}, dtype={arr.dtype}\n")
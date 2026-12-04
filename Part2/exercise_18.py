import numpy as np

np.random.seed(0)

for dim in [3, 5, 10]:
    u = np.random.randint(1, 10, size=dim)
    v = np.random.randint(1, 10, size=dim)

    dot_func = np.dot(u, v)
    dot_op = u @ v

    print(f"Vector {dim} phan tu:")
    print(f"  np.dot(u, v) = {dot_func}")
    print(f"  u @ v        = {dot_op}")
    print(f"  Ket qua giong nhau: {np.isclose(dot_func, dot_op)}\n")
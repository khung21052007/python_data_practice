import numpy as np


def euclidean_distance(v1, v2):
    v1 = np.asarray(v1, dtype=float)
    v2 = np.asarray(v2, dtype=float)
    return float(np.linalg.norm(v1 - v2))


pairs = [
    ([0, 0], [3, 4]),
    ([1.5, 2.0, -1.0], [4.5, 6.0, 3.0]),
    ([1, 2, 3, 4], [1, 2, 3, 4]),
]

for v1, v2 in pairs:
    dist = euclidean_distance(v1, v2)
    print(f"Khoang cach giua {v1} va {v2}: {dist:.4f}")
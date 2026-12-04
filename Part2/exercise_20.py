import numpy as np

def simulate_dice(n_rolls):
    rolls = np.random.randint(1, 7, size=n_rolls)
    faces, counts = np.unique(rolls, return_counts=True)
    probs = counts / n_rolls
    theoretical = 1 / 6
    print(f"=== Mo phong {n_rolls:,} lan tung ===")
    for face, count, prob in zip(faces, counts, probs):
        diff = abs(prob - theoretical)
        print(f"Mat {face}: {count:6d} lan | Thuc nghiem: {prob:.5f} | Ly thuyet: {theoretical:.5f} | Sai lech: {diff:.5f}")
    print()
np.random.seed(42)
simulate_dice(10_000)
simulate_dice(100_000)
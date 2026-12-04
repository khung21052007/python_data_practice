import numpy as np

np.random.seed(42)
n_samples = 100
x1 = np.random.normal(0, 1, n_samples)
x2 = 2 * x1 + np.random.normal(0, 0.3, n_samples)   
x3 = -1.5 * x1 + np.random.normal(0, 0.5, n_samples) 
x4 = np.random.normal(0, 1, n_samples)             
data = np.column_stack([x1, x2, x3, x4])
var_names = ["x1", "x2", "x3", "x4"]

corr_matrix = np.corrcoef(data, rowvar=False)
print("Ma tran tuong quan:\n", np.round(corr_matrix, 3))

upper_idx = np.triu_indices_from(corr_matrix, k=1)
abs_corrs = np.abs(corr_matrix[upper_idx])
best_pos = np.argmax(abs_corrs)
i, j = upper_idx[0][best_pos], upper_idx[1][best_pos]
print(f"\nCap bien tuong quan manh nhat: ({var_names[i]}, {var_names[j]}) voi r = {corr_matrix[i, j]:.3f}")
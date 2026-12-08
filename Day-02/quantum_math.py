import numpy as np

# ==========================================
# Practical 1: Complex Numbers
# ==========================================
print("--- Practical 1: Complex Numbers ---")
z = 3 + 2j
print("Real & Imaginary:", z.real, z.imag)     # 3.0 2.0
print("Conjugate:", np.conj(z))              # (3-2j)
print("Magnitude:", abs(z))                  # 3.605551275463989
print("z * z*:", z * np.conj(z))             # (13+0j)


# ==========================================
# Practical 2: Matrix Multiplication & Transpose
# ==========================================
print("\n--- Practical 2: Matrix Operations ---")
A = np.array([[1, 2],
              [3, 4]])
B = np.array([[0, 1],
              [1, 0]])

print("A @ B:\n", A @ B)                     # [[2 1], [4 3]]
print("Transpose (A.T):\n", A.T)             # [[1 3], [2 4]]
print("Conjugate Transpose:\n", A.conj().T)  # [[1 3], [2 4]]


# ==========================================
# Practical 3: Eigenvalues & Eigenvectors
# ==========================================
print("\n--- Practical 3: Eigenvalues & Eigenvectors ---")
X = np.array([[0, 1], 
              [1, 0]])
vals, vecs = np.linalg.eig(X)

print("Eigenvalues:", vals)                  # [ 1. -1.]
print("Eigenvectors (columns):\n", vecs)


# ==========================================
# Practical 4: Tensor Product
# ==========================================
print("\n--- Practical 4: Tensor Product ---")
ket0 = np.array([1, 0])
ket1 = np.array([0, 1])

# Joins two single-qubit states into |01>
ket01 = np.kron(ket0, ket1)
print("|0> tensor |1>:", ket01)              # [0 1 0 0]


# ==========================================
# Practical 5: Quantum State Vector
# ==========================================
print("\n--- Practical 5: Quantum State Vector ---")
psi = np.array([1, 1]) / np.sqrt(2)
print("Superposition state |psi>:", psi)     # [0.70710678 0.70710678]
print("Measurement probabilities:", np.abs(psi) ** 2)  # [0.5 0.5]


# ==========================================
# Practical 6: State Normalization
# ==========================================
print("\n--- Practical 6: State Normalization ---")
v = np.array([3, 4])
n = np.linalg.norm(v)                        # 5.0
v_normalized = v / n                         # [0.6 0.8]

print("Normalized vector:", v_normalized)
print("Probabilities:", np.abs(v_normalized) ** 2)     # [0.36 0.64]
print("Total probability:", np.sum(np.abs(v_normalized) ** 2))  # 1.0

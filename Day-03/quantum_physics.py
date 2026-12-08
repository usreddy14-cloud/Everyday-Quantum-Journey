import numpy as np
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

# ==========================================
# Practical 1: Double-Slit Simulation
# ==========================================
print("--- Practical 1: Double-Slit Simulation ---")
x = np.linspace(-10, 10, 1000)
I = np.cos(np.pi * 10 / 50) ** 2 * np.cos(np.pi * x / 2) ** 2  # Interference envelope
# Using the exact PDF intensity formula:
I_pdf = np.cos(np.pi * x / 5.0) ** 2
hits = np.random.choice(x, size=5000, p=I_pdf / I_pdf.sum())

plt.figure(figsize=(8, 4))
plt.hist(hits, bins=100, color="hotpink", alpha=0.8)
plt.title("Double-slit pattern")
plt.xlabel("Position on screen")
plt.ylabel("Particle hits")
plt.show()


# ==========================================
# Practical 2: Wave Interference
# ==========================================
print("\n--- Practical 2: Wave Interference ---")
t = np.linspace(0, 4 * np.pi, 500)
w = np.sin(t)

plt.figure(figsize=(8, 4))
plt.plot(t, w + np.sin(t), label="Constructive (in phase)")
plt.plot(t, w + np.sin(t + np.pi), label="Destructive (out of phase)")
plt.title("Quantum Wave Interference")
plt.legend()
plt.show()


# ==========================================
# Practical 3: Measurement Probabilities
# ==========================================
print("\n--- Practical 3: Measurement Probabilities ---")
amps = np.array([0.6, 0.8])
probs = np.abs(amps) ** 2

print("Probabilities:", probs)          # [0.36 0.64]
print("Total probability:", probs.sum())  # 1.0


# ==========================================
# Practical 4: State Collapse
# ==========================================
print("\n--- Practical 4: State Collapse ---")
rng = np.random.default_rng()
runs = rng.choice([0, 1], size=1000, p=probs)

print("1000 measurement counts [0s, 1s]:", np.bincount(runs))  # ~[360 640]
state = [1, 0] if runs[0] == 0 else [0, 1]
print("State after first measurement collapse:", state)


# ==========================================
# Practical 5: Probability Amplitudes (Qiskit)
# ==========================================
print("\n--- Practical 5: Qiskit Statevector Amplitudes ---")
qc = QuantumCircuit(1)
qc.ry(np.pi / 3, 0)

sv = Statevector(qc)
print("Statevector amplitudes:", sv.data)          # ~[0.866+0.j, 0.5+0.j]
print("Measurement probabilities:", sv.probabilities())  # [0.75 0.25]

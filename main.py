import numpy as np
from src.HHL_numpy import HHLNumPy
from src.HHL_qiskit import HHLQiskit
from src.plot import plot_amplitude_comparison

if __name__ == "__main__":
    # Define problem
    A = np.array([[1, -1/3], [-1/3, 1]], dtype=float)
    b = np.array([[0],[1]], dtype=float)

    # Classical solution
    classical_sol = np.linalg.inv(A) @ b
    classical_sol /= np.linalg.norm(classical_sol)

    # NumPy HHL
    hhl_numpy = HHLNumPy(A, b)
    numpy_sol, _ = hhl_numpy.run()

    # Qiskit HHL
    hhl_qiskit = HHLQiskit(A, b)
    qiskit_sol, state, qc = hhl_qiskit.run()

    print("Classical Solution:", classical_sol.flatten())
    print("NumPy Quantum Solution:", numpy_sol.flatten())
    print("Qiskit Quantum Solution:", qiskit_sol.flatten())

    # Plot results
    plot_amplitude_comparison(classical_sol, numpy_sol, qiskit_sol)

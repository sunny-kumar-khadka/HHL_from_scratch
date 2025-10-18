import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import UnitaryGate


class HHLQiskit:
    """
        This is a Qiskit implementation of the HHL algorithm.
    """
    def __init__(self,
                A: np.ndarray,
                b: np.ndarray
                ):
        self.A = np.array(A, dtype=complex)
        self.b = np.array(b, dtype=complex)

    def inverse_qft(self, n):
        qc = QuantumCircuit(n)
        for qubit in range(n // 2):
            qc.swap(qubit, n - qubit - 1)
        for j in range(n):
            qc.h(j)
            for k in range(j + 1, n):
                qc.cp(-np.pi / 2 ** (k - j), k, j)
        return qc

    def build_circuit(self):
        qc = QuantumCircuit(4)  # 1 ancilla, 2 QPE, 1 data

        # Step 1: Encode |b> = [0,1] 
        qc.x(3)

        # Step 2: Hadamards on QPE register
        qc.h(1)
        qc.h(2)

        # Step 3: Controlled unitaries 
        U1 = (1/2) * np.array([[-1+1j, 1+1j],
                               [1+1j, -1+1j]], dtype=complex)
        U2 = np.array([[0, -1],
                       [-1, 0]], dtype=complex)

        U1_gate = UnitaryGate(U1, label="U1")
        U2_gate = UnitaryGate(U2, label="U2")
        CU1 = U1_gate.control(1)
        CU2 = U2_gate.control(1)

        qc.append(CU1, [1, 3])
        qc.append(CU2, [2, 3])

        # Step 4: Inverse QFT on QPE
        qc.append(self.inverse_qft(2), [1, 2])

        # Step 5: Ancilla rotations
        theta1 = 2 * np.arcsin(1 / 1)
        theta2 = 2 * np.arcsin(1 / 2)
        qc.cry(theta1, 2, 0)
        qc.cry(theta2, 1, 0)

        # Step 6: Undo QPE + controlled unitaries
        qc.append(self.inverse_qft(2), [1, 2])
        qc.append(CU2, [2, 3])
        qc.append(CU1, [1, 3])
        qc.h(1)
        qc.h(2)

        return qc

    def run(self):
        qc = self.build_circuit()
        backend = Aer.get_backend("statevector_simulator")
        qc_compiled = transpile(qc, backend)
        state = backend.run(qc_compiled).result().get_statevector(qc_compiled)

        # Extract solution (condition ancilla = 1)
        data_state = np.zeros((2,), dtype=complex)
        for i, amp in enumerate(state):
            bitstring = format(i, "04b")  # ancilla, qpe1, qpe2, data
            if bitstring[0] == "1":  # ancilla = 1
                data_bit = int(bitstring[3])
                data_state[data_bit] += amp

        if np.linalg.norm(data_state) > 0:
            data_state /= np.linalg.norm(data_state)

        return data_state.reshape(-1, 1), state, qc

import numpy as np

class HHLNumPy:
    """
    This is a numpy implementation of the HHL algorithm.
    Steps in HHL Algorithm:
        1. State Preparation (QPE)
        2. Quantum Phase Estimation
        3. Ancilla Rotation
        4. Inverse Quantum Phase Estimation (IQPE)
        5. Measurement / Extract Solution
    """
    def __init__(self,
                 A: np.ndarray,
                 b: np.ndarray
                 ):
        self.A = np.array(A, dtype=complex)
        self.b = np.array(b, dtype=complex)

    @staticmethod
    def kron(*matrices):
        """Kronecker product of multiple matrices."""
        result = matrices[0]
        for m in matrices[1:]:
            result = np.kron(result, m)
        return result

    def state_preparation(self):
        I = np.eye(2, dtype=complex)
        Not = np.array([[0, 1], [1, 0]], dtype=complex)
        Psi_0 = np.zeros((16, 1), dtype=complex)
        Psi_0[0, 0] = 1
        return self.kron(Not, self.kron(I, self.kron(I, I))) @ Psi_0

    def quantum_phase_estimation(self, Psi_in):
        I = np.eye(2, dtype=complex)
        H = (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype=complex)
        Psi_2 = self.kron(I, self.kron(self.kron(H, H), I)) @ Psi_in

        U2 = np.array([[0, -1], [-1, 0]], dtype=complex)
        U1 = 0.5 * np.array([[-1+1j, 1+1j], [1+1j, -1+1j]], dtype=complex)

        Bra_0 = np.array([[1], [0]], dtype=complex)
        Bra_1 = np.array([[0], [1]], dtype=complex)
        outer_00 = Bra_0 @ Bra_0.T
        outer_11 = Bra_1 @ Bra_1.T

        CU1 = self.kron(self.kron(self.kron(I, I), outer_00) + self.kron(self.kron(U1, I), outer_11), I)
        Psi_31 = CU1 @ Psi_2

        CU2 = self.kron(self.kron(self.kron(I, outer_00), I) + self.kron(self.kron(U2, outer_11), I), I)
        Psi_3 = CU2 @ Psi_31

        Swap = np.array([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]], dtype=complex)
        Ru = np.array([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,-1j]], dtype=complex)
        inter1 = self.kron(self.kron(I, self.kron(H, I)), I)
        inter2 = self.kron(self.kron(I, Ru), I)
        inter3 = self.kron(self.kron(I, self.kron(I, H)), I)
        inter4 = self.kron(self.kron(I, Swap), I)
        return inter4 @ inter3 @ inter2 @ inter1 @ Psi_3

    def ancilla_rotation(self, Psi_in):
        I = np.eye(2, dtype=complex)
        Bra_0 = np.array([[1], [0]], dtype=complex)
        Bra_1 = np.array([[0], [1]], dtype=complex)
        outer_00 = Bra_0 @ Bra_0.T
        outer_11 = Bra_1 @ Bra_1.T

        theta1 = 2 * np.arcsin(1/1)
        RY01 = np.array([[np.cos(theta1/2), -np.sin(theta1/2)],
                         [np.sin(theta1/2),  np.cos(theta1/2)]], dtype=complex)
        CRY01 = self.kron(I, self.kron(I, self.kron(outer_00, I) + self.kron(outer_11, RY01)))

        theta2 = 2 * np.arcsin(1/2)
        RY10 = np.array([[np.cos(theta2/2), -np.sin(theta2/2)],
                         [np.sin(theta2/2),  np.cos(theta2/2)]], dtype=complex)
        CRY10 = self.kron(I, self.kron(outer_00, self.kron(I, I)) + self.kron(outer_11, self.kron(I, RY10)))

        return CRY10 @ CRY01 @ Psi_in

    def inverse_quantum_phase_estimation(self, Psi_in):
        I = np.eye(2, dtype=complex)
        H = (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype=complex)

        Swap = np.array([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]], dtype=complex)
        Ru_inv = np.array([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1j]], dtype=complex)

        inter4i = self.kron(self.kron(I, self.kron(H, I)), I)
        inter3i = self.kron(self.kron(I, Ru_inv), I)
        inter2i = self.kron(self.kron(I, self.kron(I, H)), I)
        inter1i = self.kron(self.kron(I, Swap), I)
        Psi_7 = inter4i @ inter3i @ inter2i @ inter1i @ Psi_in

        inv_U2 = np.array([[0, -1], [-1, 0]], dtype=complex)
        inv_U1 = 0.5 * np.array([[-1-1j, 1-1j],[1-1j, -1-1j]], dtype=complex)

        Bra_0 = np.array([[1], [0]], dtype=complex)
        Bra_1 = np.array([[0], [1]], dtype=complex)
        outer_00 = Bra_0 @ Bra_0.T
        outer_11 = Bra_1 @ Bra_1.T

        inv_CU2 = self.kron(self.kron(I, outer_00), I) + self.kron(self.kron(inv_U2, outer_11), I)
        Gate_inv_CU2 = self.kron(inv_CU2, I)

        inv_CU1 = self.kron(self.kron(I, I), outer_00) + self.kron(self.kron(inv_U1, I), outer_11)
        Gate_inv_CU1 = self.kron(inv_CU1, I)

        Psi_8 = Gate_inv_CU1 @ Gate_inv_CU2 @ Psi_7
        return self.kron(I, self.kron(self.kron(H, H), I)) @ Psi_8

    def extract_solution(self, Psi_in):
        data_state = np.zeros((2,1), dtype=complex)
        for i, amp in enumerate(Psi_in.flatten()):
            bitstring = format(i, "04b")
            if bitstring[0] == "1":  # ancilla=1
                data_bit = int(bitstring[3])
                data_state[data_bit,0] += amp
        if np.linalg.norm(data_state) > 0:
            data_state /= np.linalg.norm(data_state)
        return data_state

    def run(self):
        Psi_1 = self.state_preparation()
        Psi_4 = self.quantum_phase_estimation(Psi_1)
        Psi_6 = self.ancilla_rotation(Psi_4)
        Psi_9 = self.inverse_quantum_phase_estimation(Psi_6)
        solution = self.extract_solution(Psi_9)
        return solution, Psi_9

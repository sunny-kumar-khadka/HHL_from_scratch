# HHL Algorithm Implementation from Scratch

This project is a pure NumPy and Qiskit implementations of the **Harrow-Hassidim-Lloyd (HHL) quantum algorithm** for solving linear systems of equations. The objective of this project is to learn basic quantum computing concepts and firsthand implement these concepts firstly using just pure python and then Qiskit. This project includes both **analytical explanations** and **practical implementations** to help readers gain deeper understanding of quantum computing principles through a numerical example.

## Overview

The HHL algorithm is a quantum algorithm for solving linear systems of equations of the form **A·x = b**, where A is a Hermitian matrix and b is a vector. This project provides two distinct implementations:

- **NumPy Implementation**: Direct mathematical approach using matrix operations
- **Qiskit Implementation**: Quantum circuit-based approach using Qiskit framework

### HHL Algorithm Steps

1. **State Preparation**: Encode the input vector |b⟩ into the quantum state
2. **Quantum Phase Estimation (QPE)**: Estimate eigenvalues of matrix A
3. **Ancilla Rotation**: Rotate ancilla qubit based on eigenvalue estimates
4. **Inverse QPE**: Uncompute the QPE to isolate the solution
5. **Solution Extraction**: Extract solution through conditional measurement

### Implementation Approaches

| Aspect | NumPy Implementation | Qiskit Implementation |
|--------|---------------------|----------------------|
| **Approach** | Direct matrix operations | Quantum circuit construction |
| **State Representation** | Explicit state vectors | Quantum circuit simulation |
| **Gate Implementation** | Manual matrix construction | Built-in gate library |
| **Execution** | Direct computation | Backend simulation |


## Project Structure

```
HHL_from_scratch/
├── main.py                 # Main execution script
├── requirements.txt        # Python dependencies
├── src/
│   ├── HHL_numpy.py       # NumPy implementation
│   ├── HHL_qiskit.py      # Qiskit implementation
│   └── plot.py            # Visualization utilities
├── figures/
│   └── amplitude_comparison.png
└── README.md
```

## Installation

### Prerequisites
- Python 3.8+
- Virtual environment (recommended)

### Quick Setup
```bash
# Clone the repository
git clone <repository-url>
cd HHL_from_scratch

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies from requirements.txt
pip install -r requirements.txt
```

### Manual Installation
If you prefer to install dependencies manually:
```bash
pip install numpy matplotlib scipy qiskit qiskit-aer qiskit-algorithms
```



## Quick Start

Run the main script to see both implementations in action:

```bash
python main.py
```

This will:
1. Solve the linear system A·x = b where:
   - A = [[1, -1/3], [-1/3, 1]]
   - b = [0, 1]
2. Compare Classical, NumPy HHL, and Qiskit HHL solutions
3. Generate a comparison plot




## Performance Analysis

The implementations solve the linear system:
```
A = [[1, -1/3], [-1/3, 1]]
b = [0, 1]
```

**Results:**
- **Classical Solution**: [0.316, 0.949] (normalized)
- **NumPy HHL**: [0.490, 0.872] (normalized)
- **Qiskit HHL**: [0.490, 0.872] (normalized)

Both quantum implementations show good agreement with each other and reasonable approximation to the classical solution.


![Amplitude Comparison](figures/amplitude_comparison.png)



## References

- Harrow, A. W., Hassidim, A., & Lloyd, S. (2009). Quantum algorithm for linear systems of equations. Physical Review Letters, 103(15), 150502.
- Nielsen, M. A., & Chuang, I. L. (2010). Quantum computation and quantum information. Cambridge University Press.
- Zaman, A., Morrell, H., & Wong, H. (2023). A Step-by-Step HHL Algorithm Walkthrough to Enhance Understanding of Critical Quantum Computing Concepts. IEEE Access, PP, 1-1. doi: 10.1109/ACCESS.2023.3297658
- Schleich, P., 2019. How to solve a linear system of equations using a quantum computer. [Online]. Available: http://www.acom.rwth-aachen.de/_media/3teaching/00projects/schleich.pdf.
- Qiskit Documentation: https://qiskit.org/documentation/


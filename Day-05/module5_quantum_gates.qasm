OPENQASM 3.0;
include "stdgates.inc";

// ============================================================================
// MODULE 5: Quantum Gates and Circuits (All 6 Practicals Combined)
// Note: OpenQASM 3.0 allows only one qubit/bit declaration per program.
// Uncomment ONE practical section at a time to run on IBM Quantum Composer.
// ============================================================================


// ----------------------------------------------------------------------------
// PRACTICAL 1: Individual Gate Circuits (X, Y, Z, H, S, T)
// Expected: X/Y -> 100% 1 | Z/S/T -> 100% 0 (phase change only) | H -> 50% / 50%
// ----------------------------------------------------------------------------
/*
qubit[1] q;
bit[1] c;

// Uncomment ONE gate at a time:
h q[0];
// x q[0];
// y q[0];
// z q[0];
// s q[0];
// t q[0];

c = measure q;
*/


// ----------------------------------------------------------------------------
// PRACTICAL 2: Multi-Qubit Superposition Circuits
// Expected: 8 equal bars (000 to 111), ~12.5% each (2^3 = 8 outcomes)
// ----------------------------------------------------------------------------
/*
qubit[3] q;
bit[3] c;

h q[0];
h q[1];
h q[2];

c = measure q;
*/


// ----------------------------------------------------------------------------
// PRACTICAL 3: CNOT (Controlled-NOT) Operations
// Expected: 100% on 11 (delete 'x q[0];' to get 100% on 00)
// ----------------------------------------------------------------------------
/*
qubit[2] q;
bit[2] c;

x q[0];           // set control qubit to |1>
cx q[0], q[1];    // flips target qubit q[1]

c = measure q;
*/


// ----------------------------------------------------------------------------
// PRACTICAL 4: Bell and GHZ Entanglement Circuits
// Expected: Bell -> 50% 00, 50% 11 | GHZ -> 50% 000, 50% 111
// ----------------------------------------------------------------------------
/*
// --- Option A: Bell Circuit (2 Qubits) ---
qubit[2] q;
bit[2] c;

h q[0];
cx q[0], q[1];

c = measure q;
*/

/*
// --- Option B: GHZ Circuit (3 Qubits) ---
qubit[3] q;
bit[3] c;

h q[0];
cx q[0], q[1];
cx q[0], q[2];

c = measure q;
*/


// ----------------------------------------------------------------------------
// PRACTICAL 5: Controlled Operations (Controlled-H & Toffoli / CCX)
// Expected: Controlled-H -> 50% 01, 50% 11 | Toffoli -> 100% 111
// ----------------------------------------------------------------------------
/*
// --- Option A: Controlled-Hadamard (CH) ---
qubit[2] q;
bit[2] c;

x q[0];
ch q[0], q[1];

c = measure q;
*/

/*
// --- Option B: Toffoli Gate (CCX) ---
qubit[3] q;
bit[3] c;

x q[0];
x q[1];
ccx q[0], q[1], q[2];

c = measure q;
*/


// ----------------------------------------------------------------------------
// PRACTICAL 6: Circuit Depth and Gate Count (Active by Default)
// Expected: Gate count = 4, Depth = 4 (5 including the measurement layer)
// ----------------------------------------------------------------------------
qubit[3] q;
bit[3] c;

h q[0];
cx q[0], q[1];
cx q[1], q[2];
h q[2];

c = measure q;

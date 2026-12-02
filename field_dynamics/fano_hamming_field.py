import json

# Fano plane incidence matrix (7 lines x 7 points) = [7, 4, 3] Hamming parity-check structure
FANO_LINES = [
    (0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)
]

def simulate_fano_field_correction():
    # Encode a 4-bit semantic state into a 7-bit Fano-Hamming codeword (even parity on every Fano line)
    # Valid codeword: [1, 0, 0, 1, 0, 1, 1] -> all 7 Fano triads sum to 0 mod 2
    codeword = [1, 0, 0, 1, 0, 1, 1]

    # Inject a single-bit noise perturbation at Z7 node index 4 (e_4)
    corrupted = list(codeword)
    corrupted[4] ^= 1

    # Detect syndrome across the 7 Fano lines (branchless XOR parity check)
    broken_lines = [idx for idx, (a, b, c) in enumerate(FANO_LINES) if (corrupted[a] ^ corrupted[b] ^ corrupted[c]) != 0]

    # Unique node shared by all 3 broken Fano lines identifies the exact error position
    detected_node = None
    for node in range(7):
        if all(node in FANO_LINES[l] for l in broken_lines):
            detected_node = node
            break

    restored = list(corrupted)
    if detected_node is not None:
        restored[detected_node] ^= 1

    return {
        "topology": "Fano Plane PG(2,2) / [7,4,3] Hamming Error-Correcting Field",
        "original_state": codeword,
        "corrupted_state": corrupted,
        "broken_fano_lines": broken_lines,
        "detected_error_node_z7": detected_node,
        "restored_state": restored,
        "self_healing_verified": restored == codeword
    }

if __name__ == "__main__":
    print(json.dumps(simulate_fano_field_correction(), indent=2))

import json
import math

K_BOLTZMANN = 1.380649e-23  # J/K
T_AMBIENT = 293.15          # K (20 C)
K21_MEMORY = 21             # Staccato capacity
K24_RAPIDITY = 24           # Legato propagation speed
OMEGA_RESETS = 72           # Carlstrom 0/0 = Omega reversible resets
M504_CELLS = 504

def compute_info_field_energetics():
    landauer_bit_j = K_BOLTZMANN * T_AMBIENT * math.log(2.0)
    # Classical irreversible dissipation for 504 bits vs Carlstrom Mobius reversible transport
    classical_504_j = M504_CELLS * landauer_bit_j
    # Only the 72 Omega phase-boundaries exchange negentropy with the thermal bath (0 net dissipation)
    shannon_channel_ratio = K21_MEMORY / K24_RAPIDITY  # 7/8 = 0.875

    return {
        "duality": "Memory (k21) !i Rapidity (k24)",
        "group_velocity_ratio": round(shannon_channel_ratio, 4),
        "landauer_limit_1bit_J": f"{landauer_bit_j:.4e}",
        "classical_504_erasure_J": f"{classical_504_j:.4e}",
        "mobius_carlstrom_dissipation_J": 0.0,
        "omega_phase_transfers": OMEGA_RESETS,
        "mechanism": "Information is inverted across Mobius strip (xor [rdi+12], ecx) instead of erased"
    }

if __name__ == "__main__":
    print(json.dumps(compute_info_field_energetics(), indent=2))

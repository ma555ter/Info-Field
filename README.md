# Info-Field

![Info-Field Fano-Hamming & Landauer-Carlstrom Diagram](viz/info_field_fano_hamming.svg)

**Topological Information Field Theory (`Memory !i Rapidity`), Fano-Hamming `[7,4,3]` Self-Correction & Reversible Landauer-Carlstrom Transport on $M_{504}$.**

Part of the **Euler Kernel Group / Information !i Gravitation** ecosystem:
* [**Information !i Gravitation**](https://github.com) ([**Live Web Explorer**](https://github.io))
* [**Quantum-Field**](https://github.com)
* [**Da-Vinchi-Gaudi**](https://github.com) (`DOI: 10.5281/zenodo.24723558`)
* [**Gaudi-Vortex-Thermodynamics**](https://github.com)
* [**Homo-Sapiens**](https://github.com)

## Core Principles

1. **Fano-Hamming Self-Healing Field (`field_dynamics/fano_hamming_field.py`):**
   * The 7 lines of the Fano plane $PG(2,2)$ (`0x16`) form a `[7, 4, 3]` Hamming code that detects and repairs local field perturbations across the $\mathbb{Z}_7$ lattice without external intervention.
2. **Memory (`k21`) $\leftrightarrow$ Rapidity (`k24`) Propagation:**
   * Balances static information storage ($k_{21} = 21$) against wave-front propagation ($k_{24} = 24$) at the whole-tone group velocity ratio $v_g / c = 21/24 = 7/8$.
3. **Reversible Landauer-Carlstrom Transport (`thermodynamics_info/landauer_carlstrom_balance.py`):**
   * Instead of paying the irreversible Landauer heat cost $k_B T \ln 2$ per bit, state transitions invert orientation across the Möbius strip (`xor [rdi+12], ecx`) at the 72 $\Omega = 0/0$ phase resets.

## Quick Start

```bash
python3 field_dynamics/fano_hamming_field.py
python3 thermodynamics_info/landauer_carlstrom_balance.py
```

*Author: Sergey Loginov (ORCID: 0009-0004-1837-2053) • MIT License*

# Non-Liouville All-Orders C-infinity-Flat Hilbert's Hotels, Fibonacci-Tribonacci-Penrose Quasicrystal Stealth Phasons, ADE Root-Lattice Kac-Support Laws, and Infinite 2D-8D O(d)-Non-Congruent Patterson Twins

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25768464.svg)](https://doi.org/10.5281/zenodo.25768464)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0003--2902--7856-A6CE39?logo=orcid)](https://orcid.org/0009-0003-2902-7856)
[![Paper License: CC BY 4.0](https://img.shields.io/badge/Paper-CC%20BY%204.0-lightgrey.svg)](LICENSE-PAPER.txt)
[![Code License: GPL v3](https://img.shields.io/badge/Code-GPLv3-blue.svg)](LICENSE)

**Author:** Ethan Louderback ([ORCID: 0009-0003-2902-7856](https://orcid.org/0009-0003-2902-7856))  
**Zenodo DOI:** [10.5281/zenodo.25768464](https://doi.org/10.5281/zenodo.25768464) ([Zenodo Record](https://zenodo.org/records/25768464))  
**MSC (2020):** Primary 11J82, 52C23, 17B22, 52C20; Secondary 11J81, 11R06, 11B85, 42A38, 11H06  
**Manuscript PDF:** [`paper/main.pdf`](paper/main.pdf)  
**Parent Research Archive:** [`Elouderb/operator_theory` (`65939e6`)](https://github.com/Elouderb/operator_theory/tree/65939e6)

---

## Abstract

We develop a unified theory of bounded unit-displacement (D = 1) Hilbert's Hotel rearrangements across Diophantine approximation, mathematical quasicrystals, simply-laced Lie root lattices, and high-dimensional discrete diffraction. Replacing Liouville schedules by odd-power Mahler schedules q_i = k^i and geometric schedules q_i+1/q_i -> beta > 2, we construct collision-free D = 1 rearrangements with unit prefix discrepancy |DeltaN(M)| <= 1, all-orders C^infinity-flatness, and dense-essential natural boundary |z| = 1. We prove an exact phase transition at beta = 4 forcing mu = beta - 1 for all beta >= 4, realizing the full continuum [3, infinity) and a dense algebraic spectrum via odd-preserving Perron recurrences (contrasted against Salem's closedness theorem for Pisot numbers), together with an All-Degrees Diophantine Exponent Tower (w-hat_d = d for beta >= d + 2; w_1 = ... = w_d = beta - 2 for beta >= 2d + 2).

Second, we lift stealth phason hotels onto canonical quasicrystals: the 1D Fibonacci word (mu = 2phi), the 3-letter Tribonacci/Rauzy-fractal word via exact zero-carry Zeckendorf pair-collapse, and the genuine 2D five-fold Penrose rhomb tiling via de Bruijn's pentagrid (locking 100% of infinite subsets along the horizontal Conway worm with sub-unit flip displacement phi^-1 preserving 100% of unit rhomb edges, preserving the 10-fold pure-point Bragg spectrum at rate O(R^delta_Fib-2), and achieving super-exponential stealth suppression O(phi^-3m<sup>2</sup>) at an exact 10-fold Bragg peak). Third, across all simply-laced ADE root lattices (A_2-E_8), we prove the exact Dynkin Kac-Support Law (1, 1, 2, 3, 4, 5, 7, 8) on 2Lambda^+ versus an optimal 2P-periodic crystal restoring |DeltaN| <= 1 across all 72, 126, 240 kissing vectors of E_6, E_7, E_8. Finally, via an O(d)-invariant third-moment Gram identity, we construct infinite non-congruent D = 1 Patterson homometric twin families in 2D, 3D, 4D Hurwitz D_4 (9 points), and 8D half-integer spinor E_8 (21 points). Core theorems are machine-checked in Lean 4.

---

## Repository Structure

```text
nonliouville-hotels-quasicrystal-phasons-ade-patterson/
├── paper/             # Compiled PDF (paper/main.pdf) and complete LaTeX sources
├── verification/      # Deterministic Python verification scripts + run_all.py
├── lean/              # Backing Lean 4 / Mathlib modules (zero sorry, zero custom axioms)
├── LICENSE            # GNU GPL v3.0 (repository and verification scripts)
└── LICENSE-PAPER.txt  # CC-BY-4.0 (manuscript PDF and LaTeX source)
```

### Building the Paper from LaTeX

```bash
cd paper
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

## Reproducing Computational Verification

All computer-assisted and numerical checks reported in the paper are reproduced
deterministically by the bundled standalone Python suites:

- `verification/verify_hilbert_hotel_all_orders_basebeta_5d.py`
- `verification/verify_hilbert_hotel_crossovers_patterson_roy_solenoid_5d.py`
- `verification/verify_mahler_all_orders_nonliouville_2d_eisenstein_hotel_5d.py`
- `verification/verify_higher_dim_eisenstein_quasicrystal_mahler_hotels_5d.py`
- `verification/verify_tribonacci_pisot_phason_hotels_roy_golden_corridor_5d.py`
- `verification/verify_ade_e6_e7_e8_kac_mark_penrose_quasicrystal_hotels_5d.py`

Run the full verification suite with:

```bash
python verification/run_all.py
```

(Requires Python 3.10+ with `mpmath`, `sympy`, and `numpy` as applicable.)

## Backing Lean 4 Modules

- `lean/Hyperops/Paper41HilbertHotelAllOrdersCrossovers5D.lean`
- `lean/Hyperops/Paper42MahlerHotelCatalanKatz5D.lean`
- `lean/Hyperops/Paper46PisotRootLatticeQuasicrystalHotels5D.lean`
- `lean/Hyperops/Paper49SuperellipticJacobianPisotADE5D.lean`

See [`lean/README.md`](lean/README.md) for instructions on building the complete
Lean 4 / Mathlib project at pinned commit `65939e6`.

---

## Licensing

- **Manuscript (`paper/main.pdf` and LaTeX sources):** Licensed under **CC-BY-4.0** (see [`LICENSE-PAPER.txt`](LICENSE-PAPER.txt)).
- **Companion Repository & Verification Code (`verification/`):** Licensed under **GNU GPL v3.0** (see [`LICENSE`](LICENSE)).
- **Lean 4 Modules (`lean/`):** Preserve upstream **Apache-2.0** headers for Mathlib4 compatibility (compatible with GPL-3.0).

---

## Citation

```bibtex
@misc{louderback2026_nonliouville_hotels_quasicrystal_phasons_ade_patterson,
  author = {Louderback, Ethan},
  title  = {Non-Liouville All-Orders C-infinity-Flat Hilbert's Hotels, Fibonacci-Tribonacci-Penrose Quasicrystal Stealth Phasons, ADE Root-Lattice Kac-Support Laws, and Infinite 2D-8D O(d)-Non-Congruent Patterson Twins},
  year   = {2026},
  month  = {dec},
  publisher = {Zenodo},
  doi    = {10.5281/zenodo.25768464},
  url    = {https://github.com/Elouderb/nonliouville-hotels-quasicrystal-phasons-ade-patterson},
  note   = {Zenodo Preprint (DOI: 10.5281/zenodo.25768464); ORCID: 0009-0003-2902-7856}
}
```

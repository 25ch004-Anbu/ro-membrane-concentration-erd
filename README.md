# `G-02` — 1D Spiral-Wound Reverse Osmosis (RO) Concentration Polarization & Energy Recovery Optimizer (`WaterTAP`)

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Separations & Membranes | **Tier:** Advanced | **Priority Score:** 8.92/10 (Rank #4)  
> **Contribution Class:** `Integration + Energy Recovery Audit` | **Data Provenance:** `deterministic_1d_membrane_model`

## Engineering Problem
Industrial brackish/seawater RO and ZLD-RO plants consume 2.5–6 kWh/m³ and lose flux rapidly when concentration polarization (CP) and feed-channel pressure drop trigger scaling.

## Scope & Implementation Summary
1D spiral-wound Reverse Osmosis (RO) finite-volume concentration-polarization simulator with osmotic van 't Hoff pressure, feed-spacer pressure drop, and Energy Recovery Device (PX/ERD) SEC optimization.

## Mathematical Model & Governing Equations
- Water flux: $J_w = A_w (\Delta P - \Delta \pi_m)$, film CP: $C_m = C_b \exp(J_w / k_m)$
- SEC with ERD: $SEC = \frac{\Delta P_f}{\eta_p R} - \frac{\eta_{ERD} (1-R) P_r}{\eta_p R}$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/ro-membrane-concentration-erd.git
cd ro-membrane-concentration-erd
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m ro_erd.cli --out-dir results
```

## Repository Layout
```text
ro-membrane-concentration-erd/
├── src/ro_erd/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Greenlee, L. F., et al. (2009). *Water Res.*, 43(9), 2317-2348.
- Atia, A. A., et al. (WaterTAP, NREL/NETL).

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/ro-membrane-concentration-erd`.

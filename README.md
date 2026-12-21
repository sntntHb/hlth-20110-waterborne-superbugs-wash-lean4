# HLTH-20110: Pure Lean 4 Formal Resolution of HLTH-20110: Waterborne Superbugs & SARS-CoV-2, Multi-Barrier Disinfection, and Wastewater Surveillance Lead Time

[![Verify Lean 4](https://github.com/sntntHb/hlth-20110-waterborne-superbugs-wash-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20110-waterborne-superbugs-wash-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25491156.svg)](https://doi.org/10.5281/zenodo.25491156)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20110** (Sung Hee Joo and Heechul Choi, *"Field grand challenge with emerging superbugs and the novel coronavirus (SARS-CoV-2) on plastics and in water"*, *Journal of Environmental Chemical Engineering*, 2020/2021, `doi:10.1016/j.jece.2020.104721`).

## Verification
```bash
lean -o WaterborneSuperbugsWASHResolution.olean WaterborneSuperbugsWASHResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25491156`](https://doi.org/10.5281/zenodo.25491156)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25491155`](https://doi.org/10.5281/zenodo.25491155)

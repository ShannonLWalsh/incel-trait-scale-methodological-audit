# Incel Trait Scale audit — reproducibility materials

**Version:** 1.0.0  
**Author:** Shannon L. Walsh · Independent researcher · [ORCID](https://orcid.org/0009-0009-7755-0223)

This independent repository contains aggregate-statistic checks, exploratory moment calculations, and figure-generation code for *What Does the Incel Trait Scale Measure? A psychometric and inferential audit of distress, hostility, and aggressive cognition*. It is a standalone analytical archive; neither the manuscript nor its typesetting files are part of the repository.

## Reproduction

The tested environment is Python 3.12.16 with the pinned direct dependencies in `requirements.txt`. From the repository directory, in a Python virtual environment:

```sh
python -m pip install -r requirements.txt
python run_reproduction.py
```

The runner regenerates the numerical CSVs, verification log, three figures (PNG, SVG and vector PDF), and figure-data CSVs; it then executes the numerical and asset tests. Individual scripts can also be executed independently. The unmodified release archive can be checked with `sha256sum -c SHA256SUMS` or an equivalent SHA-256 utility. Figure bytes may vary with operating system, fonts, or renderer versions; the tests check data and numerical results rather than cross-platform pixel or byte identity.

## Files and provenance

| File | Purpose |
| --- | --- |
| `verify.py` | Transcribed rounded aggregate inputs and numerical diagnostics |
| `make_figures.py` | Generates three figures and their source-data CSVs |
| `run_reproduction.py` | One-command analytical reproduction |
| `test_package.py` | Numerical regression and output integrity checks |
| `sparks_results.csv`, `signed_sensitivity.csv` | Conditional moment projections and input stress test |
| `se_audit.csv`, `taufiq_regression.csv` | Standard-error interpretation audit and aggregate regression |
| `verification.txt` | Additional diagnostic results |
| `figures/` | Three publication figures, with numerical or qualitative source data |
| `source_register.csv` | Included study citations and roles |
| `METHODS.md` | Computational assumptions and formulas |
| `CITATION.cff`, `LICENSE` | Citation and code license |

The numerical inputs are directly embedded in the code and annotated by source table. No participant-level data, restricted questionnaire, or source articles are redistributed. The source selection was purposive, not systematic. The aggregate reconstructions are conditional on rounded and sometimes inconsistent published summaries; they are not fitted respondent-level models. See the methods file for the precise limits.

## License and citation

Original analytical code is available under the MIT License. Published numerical inputs, source citations, and descriptive labels remain attributable to their original sources; no rights in third-party material are asserted. The citation metadata for the repository is recorded in `CITATION.cff`.

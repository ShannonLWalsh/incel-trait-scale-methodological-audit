# Clothing, sexual harassment and sexual violence: reproducibility materials

**Shannon L. Walsh · Independent researcher · ORCID [0009-0009-7755-0223](https://orcid.org/0009-0009-7755-0223)**

Evidence and reproducibility release 1.1, accompanying the working paper *Clothing, sexual harassment and sexual violence: what does the evidence establish?* Prior published v1.0 DOI: [10.5281/zenodo.25841927](https://doi.org/10.5281/zenodo.25841927). Repository: [GitHub](https://github.com/ShannonLWalsh/clothing-sexual-victimization-review). The repository is intentionally independent of manuscript pagination, PDF styling and cosmetic revisions; neither the paper nor earlier drafts are included. The DOI above identifies the published v1.0 working paper, not version 1.1. The persistent all-versions DOI for the working paper is [10.5281/zenodo.25841926](https://doi.org/10.5281/zenodo.25841926); this is not a version-specific DOI. See CITATION.cff and CHANGELOG.md for this reproducibility release. Release numbering tracks changes to evidence, code or interpretation independently of cosmetic manuscript revisions.

## Contents

- **supplement/** — technical supplement in PDF and Markdown, with 15 topical sections and source-specific details.
- **data/** — 242-group reconciled evidence register; 222 report identities; 43 detailed comparison groups, including the 16 selected for closer review; 39 result records; acquisition and source-verification records; 340 JBI entries (338 domain judgments including NA; two unreported results not rated); eight Adar design-specific entries; 6,080 archived PubMed/Europe PMC retrieval records and search dispositions; citation-integrity records.
- **data/postpublication/** — classification, explicit selection-feature flags, rule-derived sensitivities, source checks, prior abstract pointers; current decisions supersede conflicting historical claims.
- **data/evidence_locators/** — stable claim and report IDs, named study and supplement sections, source locators, 106-entry bibliography register and the detailed context and claim checks. Historical identifiers encode the provenance of the audit, not a constraint on current manuscript layout.
- **data/search_archive/** — archived query, fetch, membership and page logs and original inventory, from available preserved search phases. Some source files do not exist in this export; original archive hashes are historical provenance, not hashes of the reformatted public projection. One malformed source CSV row had surplus comma-separated fields joined into its final field; see the redaction/repair log.
- **data/historical_appraisal/** — earlier appraisal and sensitivity records, for provenance, not overrides of the current synthesis.
- **scripts/** and **outputs/** — current and earlier published-aggregate reconstruction code and results, including conditional feasible-table diagnostics and archived Adar sensitivity outputs. Earlier calculations document the history of the audit; overlap and earlier limitations must be retained, so these rows must not be added as independent findings.

See DATA_DICTIONARY.md for reading order and table relationships, THIRD_PARTY_SOURCES.md for source attribution, withholding decisions and limits on reuse. A complete copy of the technical supplement is included; the main paper is deliberately excluded. Third-party sources retain their respective rights and access terms.

## Reproduce the included executable results

Install Python and dependencies (tested with Python 3, NumPy 2.3.5 and SciPy 1.17.0):

    python -m pip install -r requirements.txt
    python scripts/run_all.py
    python scripts/validate_repository.py

The runner executes eight historical published-aggregate programs (280 check rows including historical overlapping diagnostics), the 27-row classification arithmetic check, one archive retrieval check (nine known items), and an additional 15-row Fayyaz coercion/mean-sum diagnostic. Ten sensitivity memberships are reconstructed from curated fields, not p-values. See outputs/validation_repository.txt. Fayyaz Welch/factorial tests and Ramezani/Flowe hypothetical tables are conditional calculations, not recovered observations. The package also preserves earlier archived summaries not independently rerun here.

Optional authorized-input reproduction: scripts/historical/adar_sensitivity_authorized_input.py accepts an authorized copy of the source Appendix B CSV or equivalent minimally structured input; that input is **not included**. Provide a private output directory outside this public repository. See ADAR_INPUT.md. Do not commit outing-level or recorder-level output.

## Interpretation and limitations

This is a structured critical review, not a registered systematic review, independent dual extraction, raw-data replication, or meta-analysis. The 242 groups include non-empirical and contextual bundles; 16 closer-review groups are an appraisal subset, not an eligible-study census. Six groups have documented separation and interpretable standalone results within stated limits; Farahat contributes a seventh, conditional table with probable separation. Adaramoye has documented separation with compromised result integrity; two individual estimates remain unreported; six further groups remain unresolved or compromised. The two unflagged standalone groups still have appraisal limitations; no group passes the illustrative strict four-domain screen. Not all sources have been formally appraised or independently verified. 6,080 source rows form 5,633 provisional identity components; 2,050 rows fall in the defined residual follow-up frame. Nine dated query arms are included, but not an all-database flow. Missing outputs or sources are not evidence of no association.

The citation-integrity layer preserves historical search accounting (164 occurrences, 104 provisional seed–work keys; 27 passage/primary-source rows, 15 context-only), an open 216-group historical queue and a later bounded check of 16 query arms, 138 visible results, 14 passage/reference checks and five gap records. The current 242-group scope queue remains open. Underlying Semantic Scholar API bibliographic/context fields in 78 ranked rows are withheld for public-release caution; the original full internal audit and its aggregate counts are preserved. No frequency-of-distortion estimate is justified.

The validator checks evidence IDs, cross-table relationships, counts, source/register integrity, supplementary document presence and restricted-file/token patterns without reading any version of the working paper. SHA256SUMS.txt refers to the original package bytes (reruns, Git line ending conversions or insertion of publication metadata can change them). Do not read historical source anchors as exact current pages or line positions. Independent source checks may require original publications. The package does not reproduce an end-to-end search, source screening or participant-level data analysis.


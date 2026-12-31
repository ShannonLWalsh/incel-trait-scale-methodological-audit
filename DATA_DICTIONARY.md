# Data dictionary and evidence navigation

CSV files are UTF-8 (some inherited files have a BOM), with a header. Treat identifiers as strings; semicolons in selected fields separate IDs. Empty fields normally indicate unavailable, inapplicable, withheld or unlinked, not zero. Check the qualification, origin, verification status and limitations before interpreting any value.

| Task | Start with | Follow |
|---|---|---|
| Identify study/report groups | data/groups.csv (id), data/corpus_scope.csv (group_id) | data/reports.csv (report_id); report_group_links.csv, report_relationships.csv, group_family_links.csv |
| Interpret personal-apparel and comparator groups | data/comparative_groups.csv (group_id, in_selected_16, role) | data/results.csv (id = group, result_id); data/result_bundles.csv (bundle_id); appraisal_scope.csv |
| Current classification and source corrections | data/postpublication/decision_register.csv; source_checks.csv | sensitivity_summary.csv; sensitivity_membership.csv; arithmetic_checks.csv; supersede conflicting historical interpretations |
| Inspect design-specific appraisal | data/jbi_appraisals.csv; data/adar_appraisals.csv | group IDs, study/domain, source locators; Y/N/U/NA, NR for unavailable result |
| Locate stable propositions and thematic sections | data/evidence_locators/abstract_evidence.csv, claim_sections.csv, atomic_claim_sections.csv | atomic_claims.csv, claims.csv, new_claims_D19.csv, source locators and named supplement sections |
| Inspect detailed linkages | atomic_report_links.csv, atomic_anchor_links.csv, claim_group_links.csv, claim_result_links.csv, claim_bundle_links.csv, claim_report_links.csv, legacy_result_links.csv, arithmetic_claim_links.csv | earlier historical_claims.csv, historical_claim_links.csv, historical_source_pointers.csv, historical_verification_overlay.csv |
| Inspect targeted checks | data/evidence_locators/D19_claims.csv, D22_claims.csv, D23_source_checks.csv, study_context_checks.csv | original source and locator; source_checks_D18.csv, targeted_verification_D19.csv, remaining_inherited_claims.csv |
| Trace citation identity | data/evidence_locators/bibliography_registry.csv (106 entries) | report_reference_checks.csv (95 inherited report identities), reports.csv; two additional secondary sources and one companion mapped separately |
| Check acquisition status | data/acquisitions.csv | data/evidence_locators/acquisition_status_changes_D25.csv; distinguish current and historical status |
| Revisit archived searches | data/search_runs.csv, search_records.csv, search_dispositions.csv | search_group_links.csv; data/search_archive/ supporting logs; links to groups are a subset, not definitive eligibility |
| Audit downstream claims | data/citation_integrity/ | methods_and_findings_D24.md, historical_L6_frame_summary.csv (aggregate historical counts), historical_* records, current_citation_scope_queue.csv, new_search_runs.csv, new_ranked_hits.csv, new_passage_checks.csv, new_retrieval_gaps.csv, new_citation_reference_links.csv |
| Review earlier analyses | data/historical_appraisal, outputs/historical | Historical appraisal and sensitivity scenario records, earlier aggregate checks; conditional enumerated scenarios are hypothetical, not observed |
| Re-run arithmetic and retrieval checks | scripts/run_all.py | outputs/*.csv, outputs/historical/*.csv; arithmetic_claim_links.csv links selected earlier check IDs to atoms |
| Read technical supplement | supplement/technical_supplement.pdf and .md | stable section names S1–S15, study headings and source-register locators |

Claim IDs are stable keys for evidence propositions or earlier paragraph-scope bundles, not fresh extraction counts. Group-level records are analytic groupings, not independent samples. Several reports may draw on the same cohort; some result bundles cover multiple groups. Citation records include source-level, passage-level and context-only judgments of different evidential status. The historical frame summary reports pre-redaction counts, not re-identifiable cross-index matching keys. The 78 restricted Semantic Scholar-ranked occurrences have their source metadata/context fields withheld; 15 API-only passage-level judgments lack API-only work or URL fields.

Some historical source pointers refer to prior audit files in the separate private archive. These are provenance identifiers, not a promise of public availability. The latest reconciled register and attached supplement take precedence over obsolete interpretations. The repository is independent of the working paper's cosmetic changes; the thematic section pointers can be used without possessing the manuscript.


## Release 1.1 overlay

Data/postpublication contains 23 keyed decisions, including the fixed 16 and seven boundary/hold groups, sensitivity membership/summary, arithmetic checks, and 18 updated source checks. Run scripts/postpublication_classification.py with the repository path and output directory. The comparable group table keeps role_v1_0 and adds current separation and integrity columns. Existing historical claims and outcomes are retained, not counted as new findings; the overlay and current supplement supersede earlier conflicting interpretation. Workman reports share one provisional family.

Release 1.1 adds selection_features.csv (curated analytic-N, alignment and broad-score flags), ten rule-derived sensitivity scenarios, source_group_id/source_role on postpublication source checks and current group routing fields on results.csv. The latter preserve the historical result labels while identifying current group-level dispositions. The Fayyaz coercion and mean-sum outputs are exploratory summary-statistic checks, not participant data.

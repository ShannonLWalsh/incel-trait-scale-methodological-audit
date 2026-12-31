# Optional Adar outing-level analysis

The repository includes aggregate output tables and source-based calculation code, not the original outing-level source/input or recorder summary files. The archive's leave-one-recorder-out rows retain aggregate sensitivity estimates but suppress group counts/points/hours and use generic scenario numbering. The optional script does not read the public aggregate CSV as raw data.

To run the historical script, obtain an authorized copy of the source data. Install requirements.txt including pandas. Use a private destination outside the repository:

    python scripts/historical/adar_sensitivity_authorized_input.py /path/to/authorized_appendix_B.csv /path/to/private_output

The historical raw CSV has a four-line preamble and nine columns: recorder, top_tight, top_cover, bottom_tight, bottom_cover, minutes, date, score, notes. Alternatively, pass --minimal for a structurally equivalent, authorized eight-column CSV with the header recorder, top_tight, top_cover, bottom_tight, bottom_cover, minutes, date, score (no preamble). The original script reduces dates to coarse period codes and retains the anomalous-date sensitivity; assumptions, repeated/joint recorders and the single original spelling correction are retained, not new verified source corrections.

The resulting private output may contain outing-level records or recorder-level diagnostics. Do not commit it. The review does not treat weighted-score points as an incident count or these models as causal/cluster-robust evidence. This wrapper was tested privately against the authorized minimal input and reproduced all five archived output tables exactly. It cannot be independently rerun from the package alone. It requires the separately obtained input.


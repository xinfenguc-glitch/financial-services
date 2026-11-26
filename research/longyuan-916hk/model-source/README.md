# Model and report source: China Longyuan (916 HK) initiation

Run from this folder, in order:

1. `python3 run_model.py ../Longyuan_916HK_Earnings_Model.xlsx`: builds the workbook three times (base, bull, bear), snapshots the scenario outputs, then writes the final base-case file. It needs LibreOffice for recalculation; set `RECALC` in the script to your copy of the xlsx skill's `recalc.py`.
2. `mv ../Longyuan_916HK_Earnings_Model.xlsx.rows.json final.rows.json`
3. `python3 make_charts.py ../Longyuan_916HK_Earnings_Model.xlsx charts`
4. `python3 extract.py`, then `python3 -c "from report_part3 import B; import json; json.dump(B, open('report_blocks.json','w'))"`
5. `node render_docx.js report_blocks.json charts ../Longyuan_916HK_Initiation_Report.docx`

To refresh prices, edit the inputs in `comps_data.py` and the `px_h` / `px_a` / `fx` values in `build_model.py`, then rerun from step 1. Peer fundamentals in `comps_data.py` carry their source in the `src` field.

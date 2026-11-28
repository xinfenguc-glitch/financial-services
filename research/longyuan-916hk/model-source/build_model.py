"""Build China Longyuan Power (916 HK) earnings model.
All historical figures are IFRS, RMB million, from company filings on HKEXnews (see Sources tab).
Projections are formula-driven from the Inputs tab. Scenario switch: Inputs!C11 (1 Base, 2 Bull, 3 Bear).
"""
import sys, json, re
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter
from comps_data import peers, HKD_CNY
from consensus_data import CONS, SOURCE as CONS_SRC

OUT = sys.argv[1] if len(sys.argv) > 1 else "Longyuan_916HK_Earnings_Model.xlsx"
SWITCH = int(sys.argv[2]) if len(sys.argv) > 2 else 1
SNAP = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None

FONT = "Arial"
BLUE = Font(name=FONT, size=10, color="0000FF")
BLACK = Font(name=FONT, size=10, color="000000")
GREEN = Font(name=FONT, size=10, color="008000")
BOLD = Font(name=FONT, size=10, bold=True)
BOLDBLUE = Font(name=FONT, size=10, bold=True, color="0000FF")
GREY = Font(name=FONT, size=9, italic=True, color="666666")
TITLE = Font(name=FONT, size=14, bold=True, color="1F3864")
HDR = Font(name=FONT, size=10, bold=True, color="FFFFFF")
HDRFILL = PatternFill("solid", fgColor="1F3864")
SECFILL = PatternFill("solid", fgColor="D9E1F2")
YELLOW = PatternFill("solid", fgColor="FFFF00")
SNAPFILL = PatternFill("solid", fgColor="F2F2F2")
THIN = Side(style="thin", color="999999")
TOPLINE = Border(top=THIN)

F_M = '#,##0;(#,##0);"-"'
F_M1 = '#,##0.0;(#,##0.0);"-"'
F_PCT = '0.0%;(0.0%);"-"'
F_PS = '0.000;(0.000);"-"'
F_PS2 = '0.00;(0.00);"-"'
F_X = '0.0"x";(0.0"x");"-"'
F_X2 = '0.00"x";(0.00"x");"-"'
F_INT = '#,##0'

YEARS = ["2023A", "2024A", "2025A", "2026E", "2027E", "2028E", "2029E", "2030E"]
COLS = ["C", "D", "E", "F", "G", "H", "I", "J"]
HIST = COLS[:3]
PROJ = COLS[3:]
PREV = {c: get_column_letter(ord(c) - 64 - 1) for c in COLS}

wb = Workbook()
R = {}  # registry name -> row


def setw(ws, widths):
    for k, v in widths.items():
        ws.column_dimensions[k].width = v


def title(ws, text, sub=None):
    ws["A1"] = text
    ws["A1"].font = TITLE
    if sub:
        ws["A2"] = sub
        ws["A2"].font = GREY


def year_header(ws, row, label="RMB m, Dec YE", extra=None):
    ws.cell(row=row, column=1, value=label)
    for c in range(1, 12):
        ws.cell(row=row, column=c).fill = HDRFILL
        ws.cell(row=row, column=c).font = HDR
    for col, y in zip(COLS, YEARS):
        cell = ws[f"{col}{row}"]
        cell.value = y
        cell.alignment = Alignment(horizontal="right")
    ws[f"K{row}"] = extra or "Source / basis"


def section(ws, row, text):
    ws.cell(row=row, column=1, value=text).font = BOLD
    for c in range(1, 12):
        ws.cell(row=row, column=c).fill = SECFILL


def put(ws, row, key, label, unit, vals, fmt=F_M, font=None, bold=False, src=None, line=False):
    """vals: dict col->value or formula. font picks per-cell: inputs blue, formulas black, cross-sheet green."""
    assert key not in R or R.get("_sheet_" + key) == ws.title and R[key] == row, f"duplicate registry key {key}"
    R[key] = row; R["_sheet_" + key] = ws.title
    ws.cell(row=row, column=1, value=label).font = BOLD if bold else BLACK
    ws.cell(row=row, column=2, value=unit).font = GREY
    for col, v in vals.items():
        cell = ws[f"{col}{row}"]
        cell.value = v
        cell.number_format = fmt
        if font is not None:
            f = font
        elif isinstance(v, str) and v.startswith("="):
            f = GREEN if re.match(r"^=[A-Za-z]+!\$?[A-Z]+\$?(\d+|\{\w+\})$", v) else BLACK
        else:
            f = BLUE
        if bold:
            f = Font(name=FONT, size=10, bold=True, color=f.color.rgb if f.color else "000000")
        cell.font = f
        if line:
            cell.border = TOPLINE
    if src:
        ws[f"K{row}"] = src
        ws[f"K{row}"].font = GREY
    return row


def rng(row, cols=COLS):
    return {c: None for c in cols}

# =====================================================================================
# INPUTS
# =====================================================================================
wi = wb.active
wi.title = "Inputs"
title(wi, "Inputs & scenario drivers", "Blue = hardcoded input; black = formula; green = link. Yellow = key lever. Change the scenario in C11.")
setw(wi, {"A": 46, "B": 14, "C": 12, "D": 12, "E": 12, "F": 12, "G": 12, "H": 12, "I": 12, "J": 12, "K": 70})

r = 4
section(wi, r - 1, "Market data and share structure")
mk = [
    ("px_h", "Share price, H share (916 HK)", "HKD", 5.255, '0.000', "IBKR snapshot, 26-Nov-2026 05:25 UTC (intraday). Refresh before use."),
    ("px_a", "Share price, A share (001289 CH)", "RMB", 13.54, '0.00', "IBKR snapshot (delayed), 26-Nov-2026."),
    ("fx", "FX: RMB per HKD", "RMB", HKD_CNY, '0.00000', "ECB reference rate via Frankfurter API, 25-Nov-2026."),
    ("pxdate", "Price date", "", "2026-11-26", '@', "Date of market data pull."),
    ("sh_h", "H shares in issue", "m", 3317.882, '#,##0.000', "2025 Annual Report p.(Directors' report): 3,317,882,000 H shares."),
    ("sh_a", "A shares in issue", "m", 5041.934164, '#,##0.000', "2025 Annual Report: 5,041,934,164 A shares."),
]
for key, lab, u, v, fmt, s in mk:
    put(wi, r, key, lab, u, {"C": v}, fmt=fmt, src=s)
    r += 1
put(wi, r, "sh_tot", "Total shares in issue", "m", {"C": f"=C{R['sh_h']}+C{R['sh_a']}"}, fmt='#,##0.000', src="Formula."); r += 1
put(wi, r, "switch", "Scenario switch (1 = Base, 2 = Bull, 3 = Bear)", "", {"C": SWITCH}, fmt='0', src="Key lever. Scenario tab shows all three cases side by side.")
wi[f"C{r}"].fill = YELLOW; r += 1
put(wi, r, "scen_name", "Active scenario", "", {"C": f'=CHOOSE(C{R["switch"]},"Base","Bull","Bear")'}, fmt='@'); r += 1
put(wi, r, "wht", "Withholding tax on H-share dividends (non-resident enterprise)", "%", {"C": 0.10}, fmt=F_PCT,
    src="PRC 10% withholding on dividends paid to non-resident enterprise H holders; individuals vary by treaty. Assumption for net yield.")
r += 2

section(wi, r, "Valuation inputs"); r += 1
vals = [
    ("rf", "Risk-free rate (HKD/USD long bond proxy)", "%", 0.035, F_PCT, "Assumption. H-share investors price off HKD/USD rates; sensitivity on Sensitivity tab."),
    ("beta", "Equity beta", "x", 0.90, '0.00', "Assumption: regulated-like power utility with policy risk."),
    ("erp", "Equity risk premium", "%", 0.060, F_PCT, "Assumption."),
]
for key, lab, u, v, fmt, s in vals:
    put(wi, r, key, lab, u, {"C": v}, fmt=fmt, src=s); r += 1
put(wi, r, "coe", "Cost of equity", "%", {"C": f"=C{R['rf']}+C{R['beta']}*C{R['erp']}"}, fmt=F_PCT, src="CAPM."); r += 1
put(wi, r, "g_pb", "Long-run growth in P/B-ROE (Gordon) model", "%", {"C": 0.02}, fmt=F_PCT, src="Assumption: roughly nominal power-demand growth net of tariff erosion."); r += 1
put(wi, r, "kd", "Pre-tax cost of debt (long run)", "%", {"C": 0.045}, fmt=F_PCT, src="Assumption: risk-free 3.5% plus 100bp spread, so debt and equity share one base rate. Onshore funding cost (~2.2% in 9M26) reflects RMB rates the cost of equity does not use."); r += 1
put(wi, r, "tax_v", "Tax rate for WACC", "%", {"C": 0.23}, fmt=F_PCT, src="FY25 effective tax rate 22.7% (1,646/7,264)."); r += 1
put(wi, r, "dw", "Target debt / (debt + equity)", "%", {"C": 0.50}, fmt=F_PCT, src="Assumption: long-run target; book net gearing 62.9% (1H26); CR Power and Jingneng ~54%."); r += 1
put(wi, r, "wacc", "WACC", "%", {"C": f"=(1-C{R['dw']})*C{R['coe']}+C{R['dw']}*C{R['kd']}*(1-C{R['tax_v']})"}, fmt=F_PCT, src="Formula."); r += 1
put(wi, r, "g_dcf", "DCF terminal growth (FCFF)", "%", {"C": 0.01}, fmt=F_PCT, src="Assumption: below nominal GDP given tariff deflation on renewables."); r += 1
put(wi, r, "req_yld", "Required gross dividend yield (income buyer)", "%", {"C": 0.05}, fmt=F_PCT, src="Assumption: in line with HK-listed IPP/utility yields (Comps tab)."); r += 1
for key, lab, v in [("w_pb", "PT weight: P/B-ROE", 0.60), ("w_dcf", "PT weight: DCF (FCFF), reference only", 0.0), ("w_ppb", "PT weight: peer P/B", 0.20), ("w_ppe", "PT weight: peer P/E", 0.20)]:
    put(wi, r, key, lab, "%", {"C": v}, fmt=F_PCT, src="Judgement. DCF and yield-based values are shown as references and not weighted."); r += 1
r += 1

# Scenario drivers: each has Live, Base, Bull, Bear rows over F..J
section(wi, r, "Scenario drivers (live row feeds the model)"); r += 1
year_header(wi, r, "Driver", "Basis"); r += 1

def scen(key, label, unit, base, bull, bear, fmt, src):
    global r
    live = r
    put(wi, r, key, label + "  [LIVE]", unit, {c: f"=CHOOSE($C${R['switch']},{c}{r+1},{c}{r+2},{c}{r+3})" for c in PROJ}, fmt=fmt, bold=True, src=src)
    for i, (nm, arr) in enumerate([("Base", base), ("Bull", bull), ("Bear", bear)]):
        rr = r + 1 + i
        R[f"{key}_{nm.lower()}"] = rr
        wi.cell(row=rr, column=1, value=f"   {nm}").font = GREY
        for c, v in zip(PROJ, arr):
            wi[f"{c}{rr}"] = v
            wi[f"{c}{rr}"].font = BLUE
            wi[f"{c}{rr}"].number_format = fmt
            if nm == "Base":
                wi[f"{c}{rr}"].fill = YELLOW
    r += 4
    return live

scen("wind_add", "Wind capacity additions", "MW",
     [1300, 2000, 2000, 2000, 2000], [1300, 2500, 2500, 2500, 2500], [1300, 1500, 1500, 1500, 1500], F_M,
     "2026E: 9M26 +903 MW plus ~400 MW Q4. 2026 plan was 4.5 GW total commissioning (AR2025) but 1H26 capex fell 53%.")
scen("solar_add", "Solar capacity additions", "MW",
     [1750, 2000, 2000, 2000, 2000], [1750, 2500, 2500, 2500, 2500], [1750, 1500, 1500, 1500, 1500], F_M,
     "2026E: 9M26 +1,146 MW (incl. 1,090 MW Cangzhou acquisition) plus ~600 MW Q4.")
scen("wind_hrs", "Wind generation hours on avg. consolidated capacity", "hours",
     [1915, 1960, 1960, 1960, 1960], [1925, 2020, 2030, 2030, 2030], [1905, 1880, 1880, 1880, 1880], F_M,
     "Model basis = generation / average capacity (FY25: 2,017 vs reported 2,052). 2026E from 9M26 actuals + Oct-26 wind gen +15% y/y.")
scen("solar_hrs", "Solar generation hours on avg. consolidated capacity", "hours",
     [1130, 1100, 1100, 1100, 1100], [1140, 1150, 1150, 1150, 1150], [1120, 1050, 1050, 1050, 1050], F_M,
     "FY25 model basis 1,090. 2026E lifted by full-year Cangzhou contribution.")
scen("wind_px_g", "Wind revenue per MWh generated, y/y", "%",
     [-0.035, -0.03, -0.02, -0.015, -0.01], [-0.03, -0.01, 0.0, 0.0, 0.0], [-0.045, -0.05, -0.04, -0.03, -0.02], F_PCT,
     "9M26 realised RMB398/MWh vs FY25 412 (-3.3%). Doc 136 market pricing, parity mix, subsidy roll-off on oldest farms drive erosion.")
scen("solar_px_g", "Solar revenue per MWh generated, y/y", "%",
     [-0.005, -0.02, -0.02, -0.02, -0.02], [0.0, 0.0, 0.0, 0.0, 0.0], [-0.01, -0.04, -0.04, -0.03, -0.03], F_PCT,
     "9M26 realised RMB288/MWh vs FY25 285. Midday price cannibalisation is the main downside.")
scen("capex", "Capital expenditure", "RMB m",
     [15000, 18000, 18000, 18000, 18000], [15000, 22000, 22000, 22000, 22000], [15000, 14000, 14000, 14000, 14000], F_M,
     "FY25 21,071; 1H26 5,601 (-53% y/y). ~RMB4.5bn/GW blended; bull/bear move with additions.")
scen("oth_inc", "Other net income", "RMB m",
     [520, 450, 450, 450, 450], [540, 550, 550, 550, 550], [500, 350, 350, 350, 350], F_M,
     "9M26 396 vs 830 (VAT refund cut, per 1H26 interim report). Remaining: grants, CCER/other.")
scen("imp", "Impairment of non-current assets", "RMB m",
     [500, 400, 400, 400, 400], [300, 200, 200, 200, 200], [900, 1000, 1000, 1000, 1000], F_M,
     "History: FY23 2,158; FY24 1,020; FY25 89. Year-end lumpy. Normalised assumption.")
scen("d_rec", "Change in trade receivables (+ = build)", "RMB m",
     [2000, 1000, 0, -1000, -1000], [2000, -3000, -3000, -3000, -3000], [2500, 2000, 2000, 1000, 1000], F_M,
     "Mostly renewable tariff-premium (subsidy) arrears: RMB44.0bn FY25, 46.9bn 1H26. Bull = arrears settlement.")
scen("payout", "Dividend payout (% of PRC GAAP attributable profit)", "%",
     [0.30, 0.30, 0.30, 0.30, 0.30], [0.30, 0.35, 0.40, 0.40, 0.40], [0.30, 0.30, 0.30, 0.30, 0.30], F_PCT,
     "2025-27 Cash Dividend Plan: not less than 30% (HKEX ann. 28-Mar-2025). Bull assumes lift once capex slows.")
r += 1

section(wi, r, "Non-scenario projection assumptions"); r += 1
year_header(wi, r, "Assumption", "Basis"); r += 1
put(wi, r, "oth_rev", "Other revenue", "RMB m", dict(zip(PROJ, [270, 270, 270, 270, 270])), src="9M26 205; FY25 449 (incl. one-offs)."); r += 1
put(wi, r, "pers_g", "Personnel costs, y/y", "%", dict(zip(PROJ, [-0.027, 0.03, 0.03, 0.03, 0.03])), fmt=F_PCT, src="1H26 personnel -29% y/y (timing); FY26E 3,950 vs FY25 4,060."); r += 1
put(wi, r, "rm_gw", "Repairs & maintenance per GW of avg. capacity", "RMB m/GW", dict(zip(PROJ, [21.3, 23.0, 23.0, 23.0, 23.0])), fmt=F_M1, src="FY25: 1,044 / 43.6 GW = 23.9. 1H26 R&M -22% y/y."); r += 1
put(wi, r, "adm_g", "Administration expenses, y/y", "%", dict(zip(PROJ, [0.024, 0.03, 0.03, 0.03, 0.03])), fmt=F_PCT, src="Assumption."); r += 1
put(wi, r, "oox_pct", "Other operating expenses, % of revenue", "%", dict(zip(PROJ, [0.062, 0.060, 0.060, 0.060, 0.060])), fmt=F_PCT, src="FY25 5.9%; 1H26 4.3% (seasonally low)."); r += 1
put(wi, r, "da_rate", "D&A rate on average net fixed assets", "%", dict(zip(PROJ, [0.068, 0.068, 0.068, 0.068, 0.068])), fmt=F_PCT, src="FY25 6.6%; 1H26 annualised 6.8%."); r += 1
put(wi, r, "fin_rate", "Net finance cost / opening borrowings", "%", dict(zip(PROJ, [0.0218, 0.0210, 0.0205, 0.0205, 0.0205])), fmt=F_PCT, src="FY25 2.40%; 9M26 annualised 2.18%. LPR cuts and refinancing."); r += 1
put(wi, r, "assoc_in", "Share of associates and JVs", "RMB m", dict(zip(PROJ, [90, 120, 120, 120, 120])), src="9M26 62; FY25 143."); r += 1
put(wi, r, "tax", "Effective tax rate", "%", dict(zip(PROJ, [0.23, 0.23, 0.23, 0.23, 0.23])), fmt=F_PCT, src="FY25 22.7%; 9M26 22.3%; Q4 true-ups push full year higher."); r += 1
put(wi, r, "nci_pct", "Non-controlling interests, % of profit", "%", dict(zip(PROJ, [0.15, 0.15, 0.15, 0.15, 0.15])), fmt=F_PCT, src="FY25 17.5%; 9M26 14.2%."); r += 1
put(wi, r, "prc_ratio", "PRC GAAP / IFRS attributable profit", "x", dict(zip(PROJ, [0.95, 0.97, 0.97, 0.97, 0.97])), fmt='0.00', src="FY25 4,526/4,638 = 0.976; 9M26 2,817/3,007 = 0.937. Dividend is set on PRC GAAP."); r += 1
put(wi, r, "nci_div", "NCI dividends, % of NCI profit", "%", dict(zip(PROJ, [0.55, 0.55, 0.55, 0.55, 0.55])), fmt=F_PCT, src="FY25 551/980 = 56%."); r += 1
put(wi, r, "raise", "A-share placement proceeds", "RMB m", dict(zip(PROJ, [0, 5000, 0, 0, 0])), src="Up to RMB5bn; CSRC registration 21-Aug-2026 (HKEX circular 23-Nov-2026). Timing assumed 1H27."); r += 1
put(wi, r, "issue_px", "Placement issue price", "RMB", {"F": 11.50}, fmt='0.00', src="Assumption: floor is 80% of 20-day A-share average; A at RMB13.54 on 26-Nov-2026."); r += 1
put(wi, r, "cash_tgt", "Target cash balance", "RMB m", dict(zip(PROJ, [2500, 2500, 2500, 2500, 2500])), src="FY25 2,012; 1H26 2,237. Borrowings are the balancing item."); r += 1
put(wi, r, "div_paid26", "Cash dividends paid in 2026 (FY25 final)", "RMB m", {"F": 522.5}, src="FY25 final RMB0.0625/sh x 8,359.8m sh (AR2025 note 36(b)); FY25 interim paid in 2025."); r += 1
wi.freeze_panes = "C4"

# =====================================================================================
# OPERATIONS
# =====================================================================================
wo = wb.create_sheet("Operations")
title(wo, "Operating build: capacity, generation, realised price, revenue", "Consolidated basis. GWh = million kWh. Revenue per MWh is VAT-exclusive and includes green-certificate and other segment revenue.")
setw(wo, {"A": 48, "B": 10, **{c: 11 for c in COLS}, "K": 70})
r = 4; year_header(wo, r, "Operating data"); r += 1
section(wo, r, "Installed capacity (consolidated, year end)"); r += 1
put(wo, r, "wcap", "Wind", "MW", {"C": 27754.39, "D": 30408.77, "E": 32147.37, **{c: f"={PREV[c]}{r}+Inputs!{c}{R['wind_add']}" for c in PROJ}}, fmt=F_M1,
    src="AR2025 (32,147.37 end-25); FY24 results (30,408.77 end-24, 2,654.38 added in 2024)."); r += 1
put(wo, r, "scap", "Solar", "MW", {"C": 5928.18, "D": 10698.33, "E": 13840.82, **{c: f"={PREV[c]}{r}+Inputs!{c}{R['solar_add']}" for c in PROJ}}, fmt=F_M1,
    src="AR2025; FY24 results (end-23 derived: 10,698.33 - 4,826.28 + 56.13 deconsolidated)."); r += 1
put(wo, r, "ocap", "Other renewables", "MW", {"C": 36.10, "D": 36.10, "E": 6.10, **{c: f"={PREV[c]}{r}" for c in PROJ}}, fmt=F_M1, src="Biomass etc. 30 MW exited 2025."); r += 1
put(wo, r, "ccap", "Coal (disposed 2024)", "MW", {"C": 1875.0, "D": 0, "E": 0, **{c: f"={PREV[c]}{r}" for c in PROJ}}, fmt=F_M1, src="Jiangyin Sulong & Nantong Tianshenggang deconsolidated 2024 (FY24 results)."); r += 1
put(wo, r, "tcap", "Total consolidated capacity", "MW", {c: f"=SUM({c}{R['wcap']}:{c}{R['ccap']})" for c in COLS}, fmt=F_M1, bold=True, line=True, src="Check: AR2025 total 45,994.29 MW; 30-Sep-2026 48,043.21 MW."); r += 1
put(wo, r, "rcap", "Renewable capacity growth, y/y", "%", {c: f"=({c}{R['wcap']}+{c}{R['scap']})/({PREV[c]}{R['wcap']}+{PREV[c]}{R['scap']})-1" for c in COLS[1:]}, fmt=F_PCT); r += 1
put(wo, r, "awcap", "Average wind capacity", "MW", {c: f"=AVERAGE({PREV[c]}{R['wcap']},{c}{R['wcap']})" for c in COLS[1:]}, fmt=F_M1); r += 1
put(wo, r, "ascap", "Average solar capacity", "MW", {c: f"=AVERAGE({PREV[c]}{R['scap']},{c}{R['scap']})" for c in COLS[1:]}, fmt=F_M1); r += 1
put(wo, r, "atcap", "Average total renewable capacity", "GW", {c: f"=({c}{R['awcap']}+{c}{R['ascap']})/1000" for c in COLS[1:]}, fmt=F_M1); r += 1
r += 1
section(wo, r, "Generation"); r += 1
put(wo, r, "wgen", "Wind generation", "GWh", {"C": 61354.0, "D": 60550.359, "E": 63086.188, **{c: f"={c}{R['awcap']}*Inputs!{c}{R['wind_hrs']}/1000" for c in PROJ}}, fmt=F_M,
    src="AR2025: 63,086,188 MWh; FY24: 60,550,359 MWh (-1.31% y/y, so FY23 = 61,354 derived)."); r += 1
put(wo, r, "whrs", "Wind hours, model basis (gen / avg capacity)", "hours", {**{c: f"={c}{R['wgen']}/{c}{R['awcap']}*1000" for c in ["D", "E"]}, **{c: f"=Inputs!{c}{R['wind_hrs']}" for c in PROJ}}, fmt=F_M); r += 1
put(wo, r, "whrs_rep", "Memo: reported wind utilisation hours", "hours", {"C": 2346, "D": 2190, "E": 2052}, fmt=F_M, src="Company-reported (time-weighted). FY25 2,052 was 73h above industry; 9M26 1,379 (-132h y/y)."); r += 1
put(wo, r, "sgen", "Solar generation", "GWh", {"C": 4547.0, "D": 7826.961, "E": 13377.458, **{c: f"={c}{R['ascap']}*Inputs!{c}{R['solar_hrs']}/1000" for c in PROJ}}, fmt=F_M,
    src="AR2025: 13,377,458 MWh (+70.9%); FY24 7,826,961 MWh (+72.1%, so FY23 = 4,547 derived)."); r += 1
put(wo, r, "shrs", "Solar hours, model basis", "hours", {**{c: f"={c}{R['sgen']}/{c}{R['ascap']}*1000" for c in ["D", "E"]}, **{c: f"=Inputs!{c}{R['solar_hrs']}" for c in PROJ}}, fmt=F_M); r += 1
put(wo, r, "tgen", "Total renewable generation", "GWh", {c: f"={c}{R['wgen']}+{c}{R['sgen']}" for c in COLS}, fmt=F_M, bold=True, line=True); r += 1
put(wo, r, "tgen_g", "Generation growth, y/y", "%", {c: f"={c}{R['tgen']}/{PREV[c]}{R['tgen']}-1" for c in COLS[1:]}, fmt=F_PCT); r += 1
put(wo, r, "solar_mix", "Solar share of generation", "%", {c: f"={c}{R['sgen']}/{c}{R['tgen']}" for c in COLS}, fmt=F_PCT); r += 1
r += 1
section(wo, r, "Realised revenue per MWh generated (RMB, VAT-exclusive)"); r += 1
put(wo, r, "wpx", "Wind", "RMB/MWh", {**{c: f"=IS!{c}{{wrev}}/{c}{R['wgen']}*1000" for c in HIST}, **{c: f"={PREV[c]}{r}*(1+Inputs!{c}{R['wind_px_g']})" for c in PROJ}}, fmt=F_M1); r += 1
put(wo, r, "spx", "Solar", "RMB/MWh", {**{c: f"=IS!{c}{{srev}}/{c}{R['sgen']}*1000" for c in HIST}, **{c: f"={PREV[c]}{r}*(1+Inputs!{c}{R['solar_px_g']})" for c in PROJ}}, fmt=F_M1); r += 1
put(wo, r, "wtar", "Memo: reported avg. on-grid wind tariff, ex-VAT", "RMB/MWh", {"C": 455, "D": 466, "E": round(475 / 1.13, 1)}, fmt=F_M1, src="FY24 results (455/466 ex-VAT); AR2025 475 incl. VAT /1.13. 1H26: 457 incl. VAT (404 ex-VAT)."); r += 1
put(wo, r, "star", "Memo: reported avg. on-grid solar tariff, ex-VAT", "RMB/MWh", {"C": 310, "D": 296, "E": round(318 / 1.13, 1)}, fmt=F_M1, src="FY24 results; AR2025 318 incl. VAT /1.13. 1H26: 308 incl. VAT."); r += 1
r += 1
section(wo, r, "Revenue build"); r += 1
put(wo, r, "o_wrev", "Wind segment revenue", "RMB m", {c: f"={c}{R['wgen']}*{c}{R['wpx']}/1000" for c in PROJ}, fmt=F_M); r += 1
put(wo, r, "o_srev", "Solar segment revenue", "RMB m", {c: f"={c}{R['sgen']}*{c}{R['spx']}/1000" for c in PROJ}, fmt=F_M); r += 1
put(wo, r, "o_orev", "Other revenue", "RMB m", {c: f"=Inputs!{c}{R['oth_rev']}" for c in PROJ}, fmt=F_M); r += 1
wo.freeze_panes = "C5"

# =====================================================================================
# INCOME STATEMENT
# =====================================================================================
ws = wb.create_sheet("IS")
title(ws, "Income statement (IFRS, continuing operations)", "History restated for common-control combinations (latest filing used). Costs shown as positives and deducted.")
setw(ws, {"A": 48, "B": 10, **{c: 11 for c in COLS}, "K": 70})
r = 4; year_header(ws, r); r += 1
put(ws, r, "wrev", "Wind power segment revenue", "RMB m", {"C": 27725, "D": 28761, "E": 25995, **{c: f"=Operations!{c}{R['o_wrev']}" for c in PROJ}}, src="FY24 results (FY23 restated 27,725); AR2025 (FY24 restated 28,761; FY25 25,995)."); r += 1
put(ws, r, "srev", "Solar power segment revenue", "RMB m", {"C": 1609, "D": 2441, "E": 3809, **{c: f"=Operations!{c}{R['o_srev']}" for c in PROJ}}, src="Same."); r += 1
put(ws, r, "orev", "Other revenue", "RMB m", {"C": f"=C{r+1}-C{r-2}-C{r-1}", "D": f"=D{r+1}-D{r-2}-D{r-1}", "E": f"=E{r+1}-E{r-2}-E{r-1}", **{c: f"=Operations!{c}{R['o_orev']}" for c in PROJ}}, src="History = reported total less segments."); r += 1
put(ws, r, "rev", "Revenue", "RMB m", {"C": 29630.799, "D": 31464.356, "E": 30252.713, **{c: f"=SUM({c}{R['wrev']}:{c}{R['orev']})" for c in PROJ}}, bold=True, line=True, src="Reported consolidated revenue (continuing)."); r += 1
put(ws, r, "rev_g", "Revenue growth, y/y", "%", {c: f"={c}{R['rev']}/{PREV[c]}{R['rev']}-1" for c in COLS[1:]}, fmt=F_PCT); r += 1
put(ws, r, "othinc", "Other net income", "RMB m", {"C": 1270.266, "D": 1202.133, "E": 1152.055, **{c: f"=Inputs!{c}{R['oth_inc']}" for c in PROJ}}, src="Includes VAT refunds and government grants."); r += 1
r += 1
put(ws, r, "da", "Depreciation and amortisation", "RMB m", {"C": 10620.493, "D": 11594.407, "E": 12932.954,
    **{c: f"=Inputs!{c}{R['da_rate']}*(BS!{PREV[c]}{{nfa}}+(Inputs!{c}{R['capex']}-Inputs!{c}{R['imp']})/2)/(1+Inputs!{c}{R['da_rate']}/2)" for c in PROJ}},
    src="Projection: rate x average net fixed assets, solved in closed form (no circularity)."); r += 1
put(ws, r, "pers", "Personnel costs", "RMB m", {"C": 3321.287, "D": 3755.288, "E": 4060.021, **{c: f"={PREV[c]}{r}*(1+Inputs!{c}{R['pers_g']})" for c in PROJ}}); r += 1
put(ws, r, "rm", "Repairs and maintenance", "RMB m", {"C": 1058.231, "D": 1198.440, "E": 1044.421, **{c: f"=Inputs!{c}{R['rm_gw']}*Operations!{c}{R['atcap']}" for c in PROJ}}); r += 1
put(ws, r, "adm", "Administration expenses", "RMB m", {"C": 712.018, "D": 811.723, "E": 927.365, **{c: f"={PREV[c]}{r}*(1+Inputs!{c}{R['adm_g']})" for c in PROJ}}); r += 1
put(ws, r, "impn", "Impairment of non-current assets", "RMB m", {"C": 2158.168, "D": 1020.335, "E": 88.594, **{c: f"=Inputs!{c}{R['imp']}" for c in PROJ}}); r += 1
put(ws, r, "impf", "Impairment of financial assets, net", "RMB m", {"C": 71.076, "D": 86.998, "E": -5.576, **{c: 0 for c in PROJ}}, src="Projection: nil (assumption)."); r += 1
put(ws, r, "oox", "Other operating expenses", "RMB m", {"C": 1388.447, "D": 1553.233, "E": 1783.129, **{c: f"=Inputs!{c}{R['oox_pct']}*{c}{R['rev']}" for c in PROJ}}); r += 1
put(ws, r, "opex", "Total operating expenses", "RMB m", {c: f"=SUM({c}{R['da']}:{c}{R['oox']})" for c in COLS}, bold=True, line=True); r += 1
put(ws, r, "ebit", "Operating profit (EBIT)", "RMB m", {c: f"={c}{R['rev']}+{c}{R['othinc']}-{c}{R['opex']}" for c in COLS}, bold=True,
    src="Check vs reported: FY23 11,571; FY24 12,646; FY25 10,574."); r += 1
put(ws, r, "ebit_m", "EBIT margin", "%", {c: f"={c}{R['ebit']}/{c}{R['rev']}" for c in COLS}, fmt=F_PCT); r += 1
put(ws, r, "ebitda", "EBITDA (EBIT + D&A + non-current impairment)", "RMB m", {c: f"={c}{R['ebit']}+{c}{R['da']}+{c}{R['impn']}" for c in COLS}, bold=True); r += 1
put(ws, r, "ebitda_m", "EBITDA margin", "%", {c: f"={c}{R['ebitda']}/{c}{R['rev']}" for c in COLS}, fmt=F_PCT); r += 1
r += 1
put(ws, r, "finc", "Finance income", "RMB m", {"C": 240.717, "D": 146.489, "E": 66.290, **{c: 0 for c in PROJ}}, src="Projection: netted into finance cost rate."); r += 1
put(ws, r, "fexp", "Finance expenses", "RMB m", {"C": 3698.559, "D": 3579.108, "E": 3518.795, **{c: f"=Inputs!{c}{R['fin_rate']}*BS!{PREV[c]}{{borr}}" for c in PROJ}}, src="Projection: rate x opening borrowings."); r += 1
put(ws, r, "nfin", "Net finance expenses", "RMB m", {c: f"={c}{R['fexp']}-{c}{R['finc']}" for c in COLS}); r += 1
put(ws, r, "assoc", "Share of associates and JVs", "RMB m", {"C": 4.501, "D": 165.144, "E": 142.708, **{c: f"=Inputs!{c}{R['assoc_in']}" for c in PROJ}}); r += 1
put(ws, r, "pbt", "Profit before tax", "RMB m", {c: f"={c}{R['ebit']}-{c}{R['nfin']}+{c}{R['assoc']}" for c in COLS}, bold=True, line=True); r += 1
put(ws, r, "taxx", "Income tax", "RMB m", {"C": 1407.521, "D": 1676.638, "E": 1645.655, **{c: f"=Inputs!{c}{R['tax']}*{c}{R['pbt']}" for c in PROJ}}); r += 1
put(ws, r, "etr", "Effective tax rate", "%", {c: f"={c}{R['taxx']}/{c}{R['pbt']}" for c in COLS}, fmt=F_PCT); r += 1
put(ws, r, "np_c", "Profit from continuing operations", "RMB m", {c: f"={c}{R['pbt']}-{c}{R['taxx']}" for c in COLS}); r += 1
put(ws, r, "np_d", "Profit from discontinued operations (coal)", "RMB m", {"C": 253.687, "D": 682.422, "E": 0, **{c: 0 for c in PROJ}}, src="Coal segment disposed 2024."); r += 1
put(ws, r, "np", "Profit for the year", "RMB m", {c: f"={c}{R['np_c']}+{c}{R['np_d']}" for c in COLS}, bold=True, line=True); r += 1
put(ws, r, "np_oe", "  attributable to holders of other equity instruments", "RMB m", {"C": 154.901, "D": 45.823, "E": 0, **{c: 0 for c in PROJ}}, src="Perpetuals redeemed 2024."); r += 1
put(ws, r, "np_nci", "  attributable to non-controlling interests", "RMB m", {"C": 553.515, "D": 1949.631, "E": 980.473, **{c: f"=Inputs!{c}{R['nci_pct']}*{c}{R['np']}" for c in PROJ}}); r += 1
put(ws, r, "npa", "Net profit attributable to shareholders", "RMB m", {c: f"={c}{R['np']}-{c}{R['np_oe']}-{c}{R['np_nci']}" for c in COLS}, bold=True,
    src="Reported: FY23 6,255.8 (restated); FY24 6,388.9; FY25 4,637.9. 9M26 3,006.8."); r += 1
put(ws, r, "npa_g", "Growth, y/y", "%", {c: f"={c}{R['npa']}/{PREV[c]}{R['npa']}-1" for c in COLS[1:]}, fmt=F_PCT); r += 1
r += 1
section(ws, r, "Per share"); r += 1
put(ws, r, "sh_end", "Shares in issue, year end", "m", {"C": 8381.963, "D": 8359.816, "E": 8359.816, **{c: f"={PREV[c]}{r}+Inputs!{c}{R['raise']}/Inputs!$F${R['issue_px']}" for c in PROJ}}, fmt='#,##0.0', src="FY23 8,381.963m before treasury cancellation (FY24 results)."); r += 1
put(ws, r, "sh_avg", "Average shares", "m", {"C": "=C" + str(r - 1), **{c: f"=AVERAGE({PREV[c]}{r-1},{c}{r-1})" for c in COLS[1:]}}, fmt='#,##0.0'); r += 1
put(ws, r, "eps", "EPS (basic)", "RMB", {"C": 0.7464, "D": 0.7642, "E": 0.5548, **{c: f"={c}{R['npa']}/{c}{R['sh_avg']}" for c in PROJ}}, fmt=F_PS, bold=True, src="Reported EPS for history (FY23 incl. discontinued)."); r += 1
put(ws, r, "eps_g", "EPS growth, y/y", "%", {c: f"={c}{R['eps']}/{PREV[c]}{R['eps']}-1" for c in COLS[1:]}, fmt=F_PCT); r += 1
put(ws, r, "npa_prc", "Attributable profit, PRC GAAP (dividend base)", "RMB m", {"E": 4526.217, **{c: f"=Inputs!{c}{R['prc_ratio']}*{c}{R['npa']}" for c in PROJ}}, src="AR2025: RMB4,526,216,814.09 PRC GAAP."); r += 1
put(ws, r, "div_tot", "Total dividend declared for the year", "RMB m", {"C": 1865.0, "D": 1904.366, "E": 1358.470, **{c: f"=Inputs!{c}{R['payout']}*{c}{R['npa_prc']}" for c in PROJ}}, src="FY23 RMB0.2225/sh; FY24 1,904; FY25 1,358 (interim 836 + final 522)."); r += 1
put(ws, r, "sh_div", "Shares ranking for the dividend", "m", {"E": f"=E{R['sh_end']}", **{c: f"={get_column_letter(ord(c)-64+1)}{R['sh_end']}" for c in PROJ[:-1]}, "J": f"=J{R['sh_end']}"}, fmt='#,##0.0',
    src="Final dividend is paid after the next AGM, so it ranks on the following year-end share count (post-placement for FY26)."); r += 1
put(ws, r, "dps", "DPS", "RMB", {"C": 0.2225, "D": 0.2278, "E": 0.1625, **{c: f"={c}{R['div_tot']}/{c}{R['sh_div']}" for c in PROJ}}, fmt=F_PS, bold=True, src="Reported DPS for history."); r += 1
put(ws, r, "payout_ifrs", "Payout on IFRS attributable", "%", {c: f"={c}{R['div_tot']}/{c}{R['npa']}" for c in COLS}, fmt=F_PCT); r += 1
put(ws, r, "bvps", "Book value per share", "RMB", {c: f"=BS!{c}{{se}}/{c}{R['sh_end']}" for c in COLS}, fmt=F_PS2); r += 1
put(ws, r, "roe", "ROE (attributable / average shareholders' equity)", "%", {c: f"={c}{R['npa']}/AVERAGE(BS!{PREV[c]}{{se}},BS!{c}{{se}})" for c in COLS[1:]}, fmt=F_PCT); r += 1
ws.freeze_panes = "C5"

# =====================================================================================
# BALANCE SHEET
# =====================================================================================
wbs = wb.create_sheet("BS")
title(wbs, "Balance sheet (condensed)", "History: AR2025 (2024-25, restated) and FY24 results (2023, restated). Projections roll forward aggregates; borrowings balance the sheet.")
setw(wbs, {"A": 48, "B": 10, **{c: 11 for c in COLS}, "K": 70})
r = 4; year_header(wbs, r); r += 1
section(wbs, r, "Assets"); r += 1
put(wbs, r, "ppe", "  Property, plant and equipment", "RMB m", {"C": 169369.631, "D": 181646.695, "E": 189000.574}); r += 1
put(wbs, r, "rou", "  Right-of-use assets", "RMB m", {"C": 5822.986, "D": 7054.220, "E": 7783.773}); r += 1
put(wbs, r, "intg", "  Intangible assets and goodwill", "RMB m", {"C": 5142.522 + 195.617, "D": 4349.169 + 145.668, "E": 3985.359 + 145.668}); r += 1
put(wbs, r, "nfa", "Net fixed assets", "RMB m", {**{c: f"=SUM({c}{R['ppe']}:{c}{R['intg']})" for c in HIST},
    **{c: f"={PREV[c]}{r}+Inputs!{c}{R['capex']}-IS!{c}{R['da']}-IS!{c}{R['impn']}" for c in PROJ}}, bold=True); r += 1
put(wbs, r, "inv_a", "Investments in associates and JVs", "RMB m", {"C": 5994.794, "D": 5860.406, "E": 5900.077, **{c: f"={PREV[c]}{r}" for c in PROJ}}, src="Projection: flat (dividends received = share of profit)."); r += 1
put(wbs, r, "onca", "Other non-current assets (incl. deferred tax)", "RMB m", {"C": 5460.496 + 863.939, "D": 7620.459 + 840.684, "E": 7683.262 + 616.437, **{c: f"={PREV[c]}{r}" for c in PROJ}}); r += 1
put(wbs, r, "rec", "Trade and bills receivables", "RMB m", {"C": 35768.162, "D": 43614.652, "E": 43997.008, **{c: f"={PREV[c]}{r}+Inputs!{c}{R['d_rec']}" for c in PROJ}}, src="Mainly tariff-premium (subsidy) receivables; 1H26 46,912."); r += 1
put(wbs, r, "oca", "Other current assets", "RMB m", {"C": 728.926 + 3196.804 + 102.234 + 459.073 + 346.789, "D": 430.027 + 2776.574 + 88.035 + 192.797 + 158.789, "E": 399.857 + 3025.129 + 195.155 + 186.238 + 146.252, **{c: f"={PREV[c]}{r}" for c in PROJ}},
    src="Inventories, prepayments, tax recoverable, other financial assets, restricted deposits."); r += 1
put(wbs, r, "cash", "Cash at banks", "RMB m", {"C": 4810.556, "D": 3151.590, "E": 2012.139, **{c: f"=CF!{c}{{cf_end}}" for c in PROJ}}); r += 1
put(wbs, r, "ta", "Total assets", "RMB m", {c: f"=SUM({c}{R['nfa']}:{c}{R['cash']})" for c in COLS}, bold=True, line=True, src="Reported: FY23 238,263; FY24 257,930; FY25 265,077."); r += 1
r += 1
section(wbs, r, "Liabilities and equity"); r += 1
put(wbs, r, "borr", "Borrowings (current + non-current)", "RMB m", {"C": 49781.172 + 77145.035, "D": 55691.133 + 87933.985, "E": 59409.219 + 92125.171, **{c: f"={PREV[c]}{r}+CF!{c}{{cf_debt}}" for c in PROJ}}, src="1H26: 153,622."); r += 1
put(wbs, r, "lease", "Lease liabilities", "RMB m", {"C": 176.891 + 1519.933, "D": 167.586 + 2506.939, "E": 202.867 + 2777.720, **{c: f"={PREV[c]}{r}" for c in PROJ}}); r += 1
put(wbs, r, "pay", "Trade, other payables and tax payable", "RMB m", {"C": 7417.142 + 14929.072 + 458.953, "D": 6016.077 + 16635.319 + 659.531, "E": 4615.804 + 15226.993 + 347.305, **{c: f"={PREV[c]}{r}" for c in PROJ}}); r += 1
put(wbs, r, "oncl", "Other non-current liabilities (incl. deferred income, DTL)", "RMB m", {"C": 845.360 + 261.813 + 1283.013, "D": 595.425 + 345.713 + 1354.317, "E": 491.691 + 367.356 + 1091.030, **{c: f"={PREV[c]}{r}" for c in PROJ}}); r += 1
put(wbs, r, "tl", "Total liabilities", "RMB m", {c: f"=SUM({c}{R['borr']}:{c}{R['oncl']})" for c in COLS}, bold=True, line=True); r += 1
put(wbs, r, "se", "Equity attributable to shareholders", "RMB m", {"C": 71946.949, "D": 73038.899, "E": 74697.354,
    **{c: f"={PREV[c]}{r}+IS!{c}{R['npa']}+CF!{c}{{cf_div}}+Inputs!{c}{R['raise']}" for c in PROJ}}, src="FY23 includes RMB2,023m perpetual instruments (redeemed 2024)."); r += 1
put(wbs, r, "nci", "Non-controlling interests", "RMB m", {"C": 12497.196, "D": 12984.841, "E": 13724.418, **{c: f"={PREV[c]}{r}+IS!{c}{R['np_nci']}+CF!{c}{{cf_ncidiv}}" for c in PROJ}}); r += 1
put(wbs, r, "tle", "Total liabilities and equity", "RMB m", {c: f"={c}{R['tl']}+{c}{R['se']}+{c}{R['nci']}" for c in COLS}, bold=True, line=True); r += 1
put(wbs, r, "bal", "Balance check (assets - liabilities - equity)", "RMB m", {c: f"=ROUND({c}{R['ta']}-{c}{R['tle']},1)" for c in COLS}, fmt=F_M1); r += 1
r += 1
section(wbs, r, "Leverage"); r += 1
put(wbs, r, "nd", "Net debt (borrowings + leases - cash)", "RMB m", {c: f"={c}{R['borr']}+{c}{R['lease']}-{c}{R['cash']}" for c in COLS}, bold=True); r += 1
put(wbs, r, "gear", "Net gearing: ND / (ND + total equity)", "%", {c: f"={c}{R['nd']}/({c}{R['nd']}+{c}{R['se']}+{c}{R['nci']})" for c in COLS}, fmt=F_PCT, src="Company-defined: 63.3% FY25, 62.9% 1H26."); r += 1
put(wbs, r, "nd_ebitda", "Net debt / EBITDA", "x", {c: f"={c}{R['nd']}/IS!{c}{R['ebitda']}" for c in COLS}, fmt=F_X); r += 1
put(wbs, r, "rec_rev", "Receivables / revenue", "x", {c: f"={c}{R['rec']}/IS!{c}{R['rev']}" for c in COLS}, fmt=F_X2); r += 1
wbs.freeze_panes = "C5"

# =====================================================================================
# CASH FLOW
# =====================================================================================
wc = wb.create_sheet("CF")
title(wc, "Cash flow", "History: reported headline lines only (AR2024, AR2025). Projections are indirect and fully linked; borrowings balance to the target cash level.")
setw(wc, {"A": 48, "B": 10, **{c: 11 for c in COLS}, "K": 70})
r = 4; year_header(wc, r); r += 1
put(wc, r, "cf_np", "Profit for the year", "RMB m", {c: f"=IS!{c}{R['np']}" for c in PROJ}); r += 1
put(wc, r, "cf_da", "Add: D&A", "RMB m", {c: f"=IS!{c}{R['da']}" for c in PROJ}); r += 1
put(wc, r, "cf_imp", "Add: non-current asset impairment", "RMB m", {c: f"=IS!{c}{R['impn']}" for c in PROJ}); r += 1
put(wc, r, "cf_wc", "Less: increase in receivables", "RMB m", {c: f"=-Inputs!{c}{R['d_rec']}" for c in PROJ}); r += 1
put(wc, r, "cfo", "Operating cash flow (after interest)", "RMB m", {"C": 14333.044, "D": 17109.383, "E": 21832.566, **{c: f"=SUM({c}{R['cf_np']}:{c}{R['cf_wc']})" for c in PROJ}}, bold=True, line=True,
    src="Reported CFO is before interest paid (RMB3.3-3.6bn p.a. in financing); projection deducts interest via profit."); r += 1
put(wc, r, "cf_capex", "Capital expenditure", "RMB m", {"C": -23829.793, "D": -26880.917, "E": -23908.895, **{c: f"=-Inputs!{c}{R['capex']}" for c in PROJ}}, src="Reported: payments for PP&E, ROU and intangibles."); r += 1
put(wc, r, "fcf", "Free cash flow (CFO + capex)", "RMB m", {c: f"={c}{R['cfo']}+{c}{R['cf_capex']}" for c in COLS}, bold=True, line=True,
    src="History overstates FCF vs projections by interest paid (classified in financing)."); r += 1
put(wc, r, "cf_raise", "Equity raised", "RMB m", {c: f"=Inputs!{c}{R['raise']}" for c in PROJ}); r += 1
put(wc, r, "cf_div", "Dividends paid to shareholders", "RMB m", {"C": -981.528, "D": -1865.835, "E": -2740.348, "F": f"=-Inputs!F{R['div_paid26']}", **{c: f"=-IS!{PREV[c]}{R['div_tot']}" for c in PROJ[1:]}}); r += 1
put(wc, r, "cf_ncidiv", "Dividends paid to non-controlling interests", "RMB m", {"C": -790.889, "D": -746.865, "E": -550.963, **{c: f"=-Inputs!{c}{R['nci_div']}*IS!{c}{R['np_nci']}" for c in PROJ}}); r += 1
put(wc, r, "cf_debt", "Net change in borrowings (balancing item)", "RMB m", {c: f"=Inputs!{c}{R['cash_tgt']}-BS!{PREV[c]}{R['cash']}-({c}{R['fcf']}+{c}{R['cf_raise']}+{c}{R['cf_div']}+{c}{R['cf_ncidiv']})" for c in PROJ}); r += 1
put(wc, r, "cf_net", "Net change in cash", "RMB m", {c: f"={c}{R['fcf']}+{c}{R['cf_raise']}+{c}{R['cf_div']}+{c}{R['cf_ncidiv']}+{c}{R['cf_debt']}" for c in PROJ}, bold=True, line=True); r += 1
put(wc, r, "cf_end", "Closing cash", "RMB m", {c: f"=BS!{PREV[c]}{R['cash']}+{c}{R['cf_net']}" for c in PROJ}); r += 1
r += 1
put(wc, r, "fcfe_ps", "FCF after dividends to NCI, per share", "RMB", {c: f"=({c}{R['fcf']}+{c}{R['cf_ncidiv']})/IS!{c}{R['sh_avg']}" for c in PROJ}, fmt=F_PS); r += 1
put(wc, r, "div_cover", "Dividend cover by FCF (FCF less NCI dividends / dividends paid)", "x", {c: f"=IFERROR(({c}{R['fcf']}+{c}{R['cf_ncidiv']})/-{c}{R['cf_div']},0)" for c in PROJ}, fmt=F_X); r += 1
wc.freeze_panes = "C5"

# =====================================================================================
# INTERIM (estimate path)
# =====================================================================================
wq = wb.create_sheet("Interim")
title(wq, "Interim results and implied Q4", "Reported IFRS figures, RMB m. Q4 = full year less nine months. Q4 2026E is what the model needs from the fourth quarter.")
setw(wq, {"A": 40, "B": 11, "C": 11, "D": 11, "E": 11, "F": 11, "G": 11, "H": 11, "I": 11, "J": 3, "K": 60})
hdr = ["", "1H25", "1H26", "9M25", "9M26", "3Q25", "3Q26", "Q4 2025", "Q4 2026E"]
for i, h in enumerate(hdr):
    c = wq.cell(row=4, column=1 + i, value=h if i else "RMB m"); c.font = HDR; c.fill = HDRFILL
wq.cell(row=4, column=11, value="Source").font = HDR; wq.cell(row=4, column=11).fill = HDRFILL
rows = [
    ("q_rev", "Revenue", 15657.018, 14642.307, 22406.078, 21242.172, "rev"),
    ("q_oi", "Other net income", 639.938, 291.610, 830.261, 395.864, "othinc"),
    ("q_ebit", "Operating profit", 6730.206, 5405.859, 9199.502, 6928.819, "ebit"),
    ("q_fin", "Net finance expenses", 1692.979, 1585.104, 2583.780, 2476.852, "nfin"),
    ("q_pbt", "Profit before tax", 5149.453, 3857.938, 6709.413, 4513.499, "pbt"),
    ("q_np", "Profit for the period", 4174.485, 2958.289, 5497.283, 3505.142, "np"),
    ("q_npa", "Attributable to shareholders", 3519.492, 2527.329, 4680.146, 3006.787, "npa"),
]
rr = 5
for key, lab, h125, h126, m925, m926, isk in rows:
    R[key] = rr
    wq.cell(row=rr, column=1, value=lab).font = BLACK
    for col, v in zip("BCDE", [h125, h126, m925, m926]):
        wq[f"{col}{rr}"] = v; wq[f"{col}{rr}"].font = BLUE; wq[f"{col}{rr}"].number_format = F_M
    wq[f"F{rr}"] = f"=D{rr}-B{rr}"; wq[f"G{rr}"] = f"=E{rr}-C{rr}"
    wq[f"H{rr}"] = f"=IS!E{R[isk]}-D{rr}"; wq[f"I{rr}"] = f"=IS!F{R[isk]}-E{rr}"
    for col in "FGHI":
        wq[f"{col}{rr}"].number_format = F_M; wq[f"{col}{rr}"].font = BLACK
    wq[f"K{rr}"] = "1H: 2026 interim report (HKEX 27-Aug-2026). 9M: HKEX ann. 29-Oct-2026 (9M25 restated)."; wq[f"K{rr}"].font = GREY
    rr += 1
R["q_g"] = rr
wq.cell(row=rr, column=1, value="Attributable profit, y/y").font = BOLD
for a, b, col in [("B", "C", "C"), ("D", "E", "E"), ("F", "G", "G"), ("H", "I", "I")]:
    wq[f"{col}{rr}"] = f"={b}{R['q_npa']}/{a}{R['q_npa']}-1"; wq[f"{col}{rr}"].number_format = F_PCT
rr += 2
wq.cell(row=rr, column=1, value="Operating data").font = BOLD; rr += 1
opd = [("Wind generation (GWh)", 33501, 31267.449, 46187.944, 43894.219), ("Solar generation (GWh)", 6147, 7512.678, 10354.443, 12352.004),
       ("Wind utilisation hours (reported)", 1102, 982, 1511, 1379), ("Wind tariff incl. VAT (RMB/MWh)", 477, 457, None, None), ("Solar tariff incl. VAT (RMB/MWh)", 308, 308, None, None)]
for lab, a, b, c_, d in opd:
    wq.cell(row=rr, column=1, value=lab).font = BLACK
    for col, v in zip("BCDE", [a, b, c_, d]):
        if v is not None:
            wq[f"{col}{rr}"] = v; wq[f"{col}{rr}"].font = BLUE; wq[f"{col}{rr}"].number_format = F_M
    rr += 1
wq.cell(row=rr, column=1, value="1H25 wind/solar GWh derived from 1H26 y/y changes (-6.67%, +22.22%). 1H25 solar tariff 'broadly flat' per 1H26 report.").font = GREY
rr += 1
wq.cell(row=rr, column=1, value="October 2026 generation: 6,874 GWh, +22.6% y/y (wind +15.2%, solar +57.2%); YTD +3.2% (HKEX 9-Nov-2026).").font = GREY

# =====================================================================================
# COMPS
# =====================================================================================
wcp = wb.create_sheet("Comps")
title(wcp, "Comparable companies", "Prices: IBKR 26-Nov-2026 (A-shares delayed). Fundamentals: FY2025 results and 1H2026 interim announcements. LTM EPS = FY25 - 1H25 + 1H26. Yields are gross, on FY25 DPS.")
wcp["A3"] = "Screen: minimum gross yield"; wcp["A3"].font = BOLD
wcp["B3"] = 0.03; wcp["B3"].font = BLUE; wcp["B3"].number_format = F_PCT; wcp["B3"].fill = YELLOW
wcp["C3"] = "min. 1H26 EPS y/y"; wcp["C3"].font = BOLD
wcp["D3"] = 0.0; wcp["D3"].font = BLUE; wcp["D3"].number_format = F_PCT; wcp["D3"].fill = YELLOW
heads = ["Company", "Ticker", "Group", "Price", "Px ccy", "Rep ccy", "FX to px ccy", "FY25 EPS", "1H25 EPS", "1H26 EPS", "FY25 DPS", "BVPS", "Net gearing", "Gearing basis",
         "LTM EPS", "P/E FY25", "P/E LTM", "Div. yield FY25", "Payout FY25", "1H26 EPS y/y", "P/B", "Yield >= screen", "1H26 EPS y/y >= screen", "Fits brief", "Source"]
widths = [28, 10, 18, 8, 6, 6, 8, 8, 8, 8, 8, 8, 9, 22, 8, 8, 8, 9, 9, 9, 7, 8, 10, 8, 60]
for i, (h, w) in enumerate(zip(heads, widths)):
    c = wcp.cell(row=4, column=1 + i, value=h); c.font = HDR; c.fill = HDRFILL; c.alignment = Alignment(wrap_text=True, vertical="top")
    wcp.column_dimensions[get_column_letter(1 + i)].width = w
wcp.row_dimensions[4].height = 42
row0 = 5
order = [p for p in peers if p['grp']=="Subject"] + [p for p in peers if p['grp'] in ("China renewables","Diversified IPPs") and p['tic'].endswith("HK")] + \
        [p for p in peers if p['grp'] in ("China renewables","Diversified IPPs") and not p['tic'].endswith("HK")] + [p for p in peers if p['grp']=="Defensive yield"]
for i, p in enumerate(order):
    rr = row0 + i
    fx = 1.0
    if p['rccy'] != p['pccy']:
        fx = f"=1/Inputs!$C${R['fx']}" if p['rccy'] == "CNY" else f"=Inputs!$C${R['fx']}"
    vals_ = [p['name'], p['tic'], p['grp'], p['px'], p['pccy'], p['rccy'], fx, p['eps25'], p['eps1h25'], p['eps1h26'], p['dps25'], p['bvps'], (p['gear'] / 100 if p['gear'] is not None else None), p['gdef']]
    for j, v in enumerate(vals_):
        c = wcp.cell(row=rr, column=1 + j, value=v)
        c.font = BLUE if j >= 3 and not (isinstance(v, str) and v.startswith("=")) else (GREEN if isinstance(v, str) and v.startswith("=") else BLACK)
    for j, fmt in zip(range(4, 14), ['0.000', '@', '@', '0.0000', F_PS, F_PS, F_PS, F_PS, F_PS2, F_PCT]):
        wcp.cell(row=rr, column=j).number_format = fmt
    if p['name'].startswith("China Longyuan (H") or p['tic'] == "916 HK":
        wcp[f"D{rr}"] = f"=Inputs!C{R['px_h']}"; wcp[f"D{rr}"].font = GREEN
    if p['tic'] == "001289 CH":
        wcp[f"D{rr}"] = f"=Inputs!C{R['px_a']}"; wcp[f"D{rr}"].font = GREEN
    f = {
        "O": f'=IF(OR(I{rr}="",J{rr}=""),"",H{rr}-I{rr}+J{rr})',
        "P": f'=IF(H{rr}>0,D{rr}/(H{rr}*G{rr}),"n.m.")',
        "Q": f'=IF(O{rr}="","n.a.",IF(O{rr}>0,D{rr}/(O{rr}*G{rr}),"n.m."))',
        "R": f"=K{rr}*G{rr}/D{rr}",
        "S": f"=K{rr}/H{rr}",
        "T": f'=IF(OR(I{rr}="",J{rr}=""),"n.a.",J{rr}/I{rr}-1)',
        "U": f'=IF(L{rr}="","n.a.",D{rr}/(L{rr}*G{rr}))',
        "V": f'=IF(R{rr}>=$B$3,"Yes","No")',
        "W": f'=IF(T{rr}="n.a.","n.a.",IF(T{rr}>=$D$3,"Yes","No"))',
        "X": f'=IF(AND(V{rr}="Yes",W{rr}="Yes"),"Yes","No")',
    }
    for col, fm in f.items():
        wcp[f"{col}{rr}"] = fm; wcp[f"{col}{rr}"].font = BLACK
    for col, fmt in zip("OPQRSTU", [F_PS, F_X, F_X, F_PCT, F_PCT, F_PCT, F_X2]):
        wcp[f"{col}{rr}"].number_format = fmt
    wcp[f"Y{rr}"] = p['src']; wcp[f"Y{rr}"].font = GREY
last = row0 + len(order) - 1
R["cp_first"], R["cp_last"] = row0, last
# stats for HK-listed China renewables + IPPs (H-share lines)
grp_rows = [row0 + i for i, p in enumerate(order) if p['grp'] in ("China renewables", "Diversified IPPs") and p['tic'].endswith("HK")]
def_rows = [row0 + i for i, p in enumerate(order) if p['grp'] == "Defensive yield"]
sr = last + 2
wcp.cell(row=sr, column=1, value="Statistics: HK-listed China renewables and IPPs (excl. Longyuan)").font = BOLD
stats = [("Max", "MAX"), ("75th percentile", "P75"), ("Median", "MEDIAN"), ("25th percentile", "P25"), ("Min", "MIN")]
def stat_formula(fn, col, rows_):
    assert rows_ == list(range(rows_[0], rows_[-1] + 1)), "stats rows must be contiguous"
    refs = f"{col}{rows_[0]}:{col}{rows_[-1]}"
    if fn == "P75":
        return f"=PERCENTILE({refs},0.75)"
    if fn == "P25":
        return f"=PERCENTILE({refs},0.25)"
    return f"={fn}({refs})"
for k, (lab, fn) in enumerate(stats):
    rr = sr + 1 + k
    wcp.cell(row=rr, column=1, value=lab).font = BLACK
    for col, fmt in zip("PQRSTU", [F_X, F_X, F_PCT, F_PCT, F_PCT, F_X2]):
        wcp[f"{col}{rr}"] = stat_formula(fn, col, grp_rows); wcp[f"{col}{rr}"].number_format = fmt
    if lab == "Median":
        R["cp_med"] = rr
sr2 = sr + 7
wcp.cell(row=sr2, column=1, value="Statistics: defensive yield group (hydro, nuclear, HK regulated)").font = BOLD
for k, (lab, fn) in enumerate(stats):
    rr = sr2 + 1 + k
    wcp.cell(row=rr, column=1, value=lab).font = BLACK
    for col, fmt in zip("PQRSTU", [F_X, F_X, F_PCT, F_PCT, F_PCT, F_X2]):
        wcp[f"{col}{rr}"] = stat_formula(fn, col, def_rows); wcp[f"{col}{rr}"].number_format = fmt
nr = sr2 + 8
notes = [
    "Notes: P/E and P/B convert reported-currency EPS/BVPS into the price currency at the ECB rate. LTM EPS uses each company's own last two reported halves.",
    "BVPS excludes perpetual capital where the company books it inside equity attributable (Datang Renewable, Jingneng, Huaneng, Huadian, CGN Power).",
    "Jingneng FY25 DPS includes a one-off special of RMB0.0423; regular yield is lower. Power Assets 1H26 EPS (HK$6.90) is inflated by the UKPN/UK Rails disposal gain, so LTM is n.a.",
    "Three Gorges Renewables EPS derived from attributable profit / ~28.62bn shares (assumed). CNNP 1H26 not collected. A-share-only names are reachable from HK via Stock Connect.",
    "Hong Kong and China Gas: price is the 26-Nov-2026 close; FY25 dividend (HK$0.35) was 115% of FY25 EPS.",
    "Gearing definitions differ by company (see column N); compare within a definition only. 'Fits brief' = gross yield and 1H26 EPS growth both at or above the screen thresholds in row 3 (judgement: 3% and 0%).",
]
for k, t in enumerate(notes):
    wcp.cell(row=nr + k, column=1, value=t).font = GREY
wcp.freeze_panes = "D5"

# =====================================================================================
# CONSENSUS
# =====================================================================================
wcs = wb.create_sheet("Consensus")
title(wcs, "Consensus vs our estimates", "Consensus: " + CONS_SRC)
setw(wcs, {"A": 50, "B": 10, "C": 4, "D": 4, "E": 4, **{c: 11 for c in PROJ}, "K": 70})
r = 4; year_header(wcs, r, "Consensus mean"); r += 1
for key, (lab, unit, vals) in CONS.items():
    fmt = F_PS if unit == "RMB" else ('0' if unit == "#" else F_M)
    put(wcs, r, "c_" + key, lab, unit, {c: (v if v is not None else "n.d.") for c, v in zip(PROJ, vals)}, fmt=fmt, src=("Provider value." if key != "bps" else "Close to total equity incl. minorities per share (1H26: RMB10.89); our BVPS excludes minorities."))
    r += 1
put(wcs, r, "c_ndeb", "Net debt / EBITDA (from consensus lines)", "x", {c: f'=IFERROR({c}{R["c_nd"]}/{c}{R["c_ebitda"]},"n.a.")' for c in PROJ}, fmt=F_X); r += 1
put(wcs, r, "c_payout", "Implied payout (DPS / EPS)", "%", {c: f"={c}{R['c_dps']}/{c}{R['c_eps']}" for c in PROJ}, fmt=F_PCT); r += 1
put(wcs, r, "c_chk", "Consistency: EBITDA - D&A - EBIT", "RMB m", {c: f'=IFERROR({c}{R["c_ebitda"]}-{c}{R["c_da"]}-{c}{R["c_ebit"]},"n.a.")' for c in PROJ}, fmt=F_M,
    src="Non-zero: line items come from different subsets of brokers, so consensus lines do not add up."); r += 2
year_header(wcs, r, "Our base case vs consensus"); r += 1
pairs = [("rev", "Revenue", "=IS!{c}%d" % R["rev"], F_M), ("ebitda", "EBITDA", "=IS!{c}%d" % R["ebitda"], F_M), ("ebit", "EBIT", "=IS!{c}%d" % R["ebit"], F_M),
         ("int", "Net finance expenses", "=IS!{c}%d" % R["nfin"], F_M), ("pbt", "Profit before tax", "=IS!{c}%d" % R["pbt"], F_M), ("ni", "Attributable profit", "=IS!{c}%d" % R["npa"], F_M),
         ("eps", "EPS", "=IS!{c}%d" % R["eps"], F_PS), ("dps", "DPS", "=IS!{c}%d" % R["dps"], F_PS), ("capex", "Capex", "=Inputs!{c}%d" % R["capex"], F_M), ("nd", "Net debt (incl. leases)", "=BS!{c}%d" % R["nd"], F_M)]
for key, lab, f, fmt in pairs:
    put(wcs, r, "o_" + key, "Ours: " + lab, "", {c: f.format(c=c) for c in PROJ}, fmt=fmt); r += 1
    put(wcs, r, "x_" + key, "   ours vs consensus", "%", {c: f'=IFERROR({c}{R["o_" + key]}/{c}{R["c_" + key]}-1,"n.a.")' for c in PROJ}, fmt=F_PCT); r += 1
r += 1
section(wcs, r, "What consensus FY2026 implies for the fourth quarter"); r += 1
put(wcs, r, "q4_prc9m", "9M26 attributable profit, PRC GAAP (A-share report)", "RMB m", {"F": 2817}, src="A-share 3Q26 report as reported by IT Home / 10jqka, 29-Oct-2026 (RMB2.817bn)."); r += 1
put(wcs, r, "q4_rev", "Consensus Q4 2026 revenue (FY26 less 9M26 reported)", "RMB m", {"F": f"=F{R['c_rev']}-Interim!E{R['q_rev']}"}, src="Compare Q4 2025: Interim tab."); r += 1
put(wcs, r, "q4_rev25", "Reported Q4 2025 revenue", "RMB m", {"F": f"=Interim!H{R['q_rev']}"}); r += 1
put(wcs, r, "q4_ni_ifrs", "Consensus Q4 2026 profit if consensus is IFRS", "RMB m", {"F": f"=F{R['c_ni']}-Interim!E{R['q_npa']}"}); r += 1
put(wcs, r, "q4_ni_prc", "Consensus Q4 2026 profit if consensus is PRC GAAP", "RMB m", {"F": f"=F{R['c_ni']}-F{R['q4_prc9m']}"}); r += 1
put(wcs, r, "q4_ni25", "Reported Q4 2025 attributable profit (IFRS)", "RMB m", {"F": f"=Interim!H{R['q_npa']}"}); r += 1
put(wcs, r, "q4_ours", "Our Q4 2026E attributable profit (IFRS)", "RMB m", {"F": f"=Interim!I{R['q_npa']}"}); r += 2
section(wcs, r, "NTM (next twelve months) on consensus and on our numbers"); r += 1
put(wcs, r, "ntm_w", "Weight on FY2026 (days left in 2026 / 365)", "x", {"F": f"=(DATE(2026,12,31)-DATEVALUE(Inputs!C{R['pxdate']}))/365"}, fmt='0.000',
    src="Time-weighted NTM: w x FY26 + (1 - w) x FY27, from the price date."); r += 1
put(wcs, r, "ntm_ceps", "NTM EPS, consensus", "RMB", {"F": f"=F{R['ntm_w']}*F{R['c_eps']}+(1-F{R['ntm_w']})*G{R['c_eps']}"}, fmt=F_PS); r += 1
put(wcs, r, "ntm_oeps", "NTM EPS, ours", "RMB", {"F": f"=F{R['ntm_w']}*IS!F{R['eps']}+(1-F{R['ntm_w']})*IS!G{R['eps']}"}, fmt=F_PS); r += 1
put(wcs, r, "ntm_cpe", "NTM P/E on consensus (H price)", "x", {"F": f"=Inputs!C{R['px_h']}*Inputs!C{R['fx']}/F{R['ntm_ceps']}"}, fmt=F_X); r += 1
put(wcs, r, "ntm_ope", "NTM P/E on our numbers (H price)", "x", {"F": f"=Inputs!C{R['px_h']}*Inputs!C{R['fx']}/F{R['ntm_oeps']}"}, fmt=F_X); r += 1
put(wcs, r, "ntm_cyld", "NTM gross yield on consensus DPS (H price)", "%", {"F": f"=(F{R['ntm_w']}*F{R['c_dps']}+(1-F{R['ntm_w']})*G{R['c_dps']})/Inputs!C{R['fx']}/Inputs!C{R['px_h']}"}, fmt=F_PCT); r += 1
put(wcs, r, "ntm_oyld", "NTM gross yield on our DPS (H price)", "%", {"F": f"=(F{R['ntm_w']}*IS!F{R['dps']}+(1-F{R['ntm_w']})*IS!G{R['dps']})/Inputs!C{R['fx']}/Inputs!C{R['px_h']}"}, fmt=F_PCT); r += 2
for t in ["Reading: consensus FY26 revenue needs a fourth quarter about 70% above Q4 2025, and consensus profit needs RMB1.1-1.3bn in Q4 after a loss in Q4 2025.",
          "That gap, and FY26 capex of RMB25.6bn against RMB5.6bn spent in 1H26, suggest many of the estimates predate the 1H26 and 9M26 results. We expect consensus to fall toward our numbers.",
          "FY2029-30 rest on two estimates each; treat them as indicative only."]:
    wcs.cell(row=r, column=1, value=t).font = GREY; r += 1
wcs.freeze_panes = "F5"

# =====================================================================================
# COAL EXIT (2024 disposals) AND HISTORICAL CONTRIBUTION
# =====================================================================================
wce = wb.create_sheet("Coal exit")
title(wce, "Coal exit: 2024 disposals and historical contribution of the coal segment",
      "Jiangyin Sulong (1,215 MW coal + 26 MW PV) and Nantong Tianshenggang (660 MW coal). RMB m. Sources in column K.")
setw(wce, {"A": 52, "B": 10, "C": 11, "D": 11, "E": 11, "F": 11, "G": 11, "H": 11, "I": 11, "J": 3, "K": 70})
r = 4
section(wce, r, "A) Disposal valuation"); r += 1
for c, h in zip("CD", ["Jiangyin Sulong", "Nantong Tiandian"]):
    wce[f"{c}{r}"] = h; wce[f"{c}{r}"].font = BOLD
r += 1
put(wce, r, "ce_how", "How it left the group", "", {"C": "27% sold by tender", "D": "Control lost; 31.94% kept"}, fmt='@',
    src="HKEX ann. 27-Jun-2024 and 23-Aug-2024 (Jiangyin); FY24 results note 4 (Nantong: concert-party agreement terminated Oct-2024)."); r += 1
put(wce, r, "ce_buyer", "Counterparty", "", {"C": "Jiangyin Power (Jiangyin city SASAC)", "D": "n/a (no sale)"}, fmt='@', src="HKEX ann. 23-Aug-2024: ultimate owner is the State-owned Assets Supervision and Administration Office of Jiangyin People's Government."); r += 1
put(wce, r, "ce_cap", "Capacity (MW)", "MW", {"C": 1240.764, "D": 660.0}, fmt=F_M1, src="Jiangyin: 1,215 MW coal + 25.764 MW PV (ann. 27-Jun-2024). Nantong: 1,875 MW coal exit less Jiangyin 1,215 MW (FY24 results)."); r += 1
put(wce, r, "ce_stake", "Longyuan's equity interest", "%", {"C": 0.27, "D": 0.3194}, fmt=F_PCT, src="Consolidated via voting agreements despite minority stakes."); r += 1
put(wce, r, "ce_val", "Value of Longyuan's stake (cash consideration / fair value retained)", "RMB m", {"C": 1319.15007, "D": 1229.505}, src="Jiangyin: final tender price = minimum price. Nantong: fair value of retained interest at loss of control (FY24 note 4)."); r += 1
put(wce, r, "ce_val100", "Implied value of 100% equity", "RMB m", {c: f"={c}{R['ce_val']}/{c}{R['ce_stake']}" for c in "CD"}); r += 1
put(wce, r, "ce_appr", "Independent appraisal of 100% equity (asset-based, 30-Jun-2023)", "RMB m", {"C": 4885.741}, src="China United Assets Appraisal Group (ann. 27-Jun-2024)."); r += 1
put(wce, r, "ce_na", "Net assets (100%)", "RMB m", {"C": 3375.501, "D": 3062.104}, src="Jiangyin: 31-Dec-2023, PRC GAAP (ann. 27-Jun-2024). Nantong: 31-Dec-2024, equity attributable to the associate's holders (AR2025 note 21)."); r += 1
put(wce, r, "ce_np", "Net profit (100%)", "RMB m", {"C": 484.686, "D": 149.753}, src="Jiangyin: FY2023, PRC GAAP, includes investment income. Nantong: FY2025 (AR2025 note 21)."); r += 1
put(wce, r, "ce_rev", "Revenue (100%)", "RMB m", {"C": 6355.504, "D": 1637.060}, src="Jiangyin FY2023 (incl. coal sales); Nantong FY2025."); r += 1
put(wce, r, "ce_pb", "Implied P/B", "x", {c: f"={c}{R['ce_val100']}/{c}{R['ce_na']}" for c in "CD"}, fmt=F_X2); r += 1
put(wce, r, "ce_pe", "Implied P/E", "x", {c: f"={c}{R['ce_val100']}/{c}{R['ce_np']}" for c in "CD"}, fmt=F_X); r += 1
put(wce, r, "ce_mw", "Implied equity value per MW", "RMB m/MW", {c: f"={c}{R['ce_val100']}/{c}{R['ce_cap']}" for c in "CD"}, fmt=F_PS2); r += 1
put(wce, r, "ce_lypb", "Memo: Longyuan P/B at H price (end-2026E book)", "x", {"C": f"=Inputs!C{R['px_h']}*Inputs!C{R['fx']}/IS!F{R['bvps']}"}, fmt=F_X2); r += 2
section(wce, r, "B) Accounting for the exit (FY2024)"); r += 1
for key, lab, v, s_ in [("ce_cons", "Cash consideration", 1319.150, "FY24 results note 4(c)"), ("ce_fvret", "Fair value of interest retained as associate", 1229.505, "FY24 note 4(c)"),
                        ("ce_book", "Less: carrying amount of net assets attributable to shareholders", -1902.652, "FY24 note 4(c)")]:
    put(wce, r, key, lab, "RMB m", {"C": v}, src=s_); r += 1
put(wce, r, "ce_gain", "Gain on sale of discontinued operations (pre-tax)", "RMB m", {"C": f"=SUM(C{R['ce_cons']}:C{R['ce_book']})"}, bold=True, src="Reported: 646.0"); r += 1
put(wce, r, "ce_gtax", "Income tax on the gain", "RMB m", {"C": -213.339}, src="FY24 note 4(a)"); r += 1
put(wce, r, "ce_gnet", "Gain after tax", "RMB m", {"C": f"=C{R['ce_gain']}+C{R['ce_gtax']}"}, bold=True); r += 1
put(wce, r, "ce_cash", "Net cash inflow (consideration less cash deconsolidated)", "RMB m", {"C": 1116.521}, src="FY24 note 4(c)"); r += 1
put(wce, r, "ce_debt", "Borrowings deconsolidated", "RMB m", {"C": 790.754 + 1097.321}, src="FY24 note 4(c): non-current 790.8 + current 1,097.3"); r += 2
section(wce, r, "C) Coal segment contribution, 2018-2024 (as first reported each year)"); r += 1
yrs = ["2018", "2019", "2020", "2021", "2022", "2023", "2024*"]
cols = "CDEFGHI"
for c, y in zip(cols, yrs):
    wce[f"{c}{r}"] = y; wce[f"{c}{r}"].font = HDR; wce[f"{c}{r}"].fill = HDRFILL; wce[f"{c}{r}"].alignment = Alignment(horizontal="right")
wce[f"A{r}"] = "RMB m"; wce[f"A{r}"].font = HDR; wce[f"A{r}"].fill = HDRFILL; wce[f"B{r}"].fill = HDRFILL; r += 1
hist = [
    ("cs_rev", "Coal segment revenue", [7314, 7784, 7593, 12461, 11716, 8418.208, 5699.828], "Results announcements FY2019-FY2023 (segment MD&A); 2024 = discontinued operations to disposal dates (FY24 note 4)."),
    ("cs_trade", "  of which coal trading", [3262, 3657, 3784, 7695, 6423, 3242, None], "Same."),
    ("cs_op", "Coal segment operating profit", [383, 570, 526, 351, 441, 394.869, 247.735], "Same."),
    ("g_rev", "Group revenue (as first reported)", [26387.923, 27540.630, 28667.181, 37195.458, 39861.647, 37638.426, None], "Consolidated revenue in each year's results announcement."),
    ("g_op", "Group operating profit (as first reported)", [9242.032, 9946.226, 10056.044, 12557.816, 11902.935, 11807.345, 12862.494], "Same; 2024 = continuing 12,614.8 (FY24 results) + discontinued 247.7."),
    ("cs_np", "Coal segment net profit (incl. 2024 disposal gain)", [None, None, None, None, None, 253.687, 682.422], "FY24 note 4(a)."),
    ("cs_npa", "  attributable to Longyuan shareholders", [None, None, None, None, None, 66.636, 504.155], "FY24 note 4(a); 2024 includes the after-tax gain of 432.7."),
    ("g_npa", "Group profit attributable to equity holders", [None, None, None, 7432.663, 5130.763, 6410.655, 6434.743], "AR2025 five-year summary."),
]
for key, lab, vals, s_ in hist:
    put(wce, r, key, lab, "RMB m", {c: v for c, v in zip(cols, vals) if v is not None}, src=s_); r += 1
put(wce, r, "cs_revsh", "Coal share of group revenue", "%", {c: f"={c}{R['cs_rev']}/{c}{R['g_rev']}" for c in cols[:6]}, fmt=F_PCT); r += 1
put(wce, r, "cs_opsh", "Coal share of group operating profit", "%", {c: f"={c}{R['cs_op']}/{c}{R['g_op']}" for c in cols}, fmt=F_PCT); r += 1
put(wce, r, "cs_npash", "Coal share of attributable profit", "%", {c: f"={c}{R['cs_npa']}/{c}{R['g_npa']}" for c in "HI"}, fmt=F_PCT); r += 1
put(wce, r, "cs_ecshare", "Longyuan's economic share of coal net profit", "%", {c: f"={c}{R['cs_npa']}/{c}{R['cs_np']}" for c in "H"}, fmt=F_PCT, src="2023: 26% (minorities held 73% of Jiangyin and 68% of Nantong)."); r += 2
for t in ["* 2024 covers January to the disposal dates (September for Jiangyin, October for Nantong).",
          "Group figures are as first reported, before later restatements for common-control acquisitions, so shares are approximate.",
          "Before 2023 the company did not disclose coal profit attributable to shareholders; its economic interest was 27% (Jiangyin) and 31.94% (Nantong)."]:
    wce.cell(row=r, column=1, value=t).font = GREY; r += 1
wce.freeze_panes = "C4"

# =====================================================================================
# VALUATION
# =====================================================================================
wv = wb.create_sheet("Valuation")
title(wv, "Valuation and price target", "12-month view. Per-share values in RMB converted to HKD at Inputs FX. Post-placement share count used where the RMB5bn raise is included.")
setw(wv, {"A": 52, "B": 12, "C": 13, "D": 13, "E": 13, "F": 13, "G": 13, "H": 13, "I": 3, "J": 3, "K": 60})
r = 4
section(wv, r, "1) P/B vs ROE (Gordon growth)"); r += 1
put(wv, r, "v_roe27", "ROE 2027E", "%", {"C": f"=IS!G{R['roe']}"}, fmt=F_PCT); r += 1
put(wv, r, "v_roe28", "ROE 2028E", "%", {"C": f"=IS!H{R['roe']}"}, fmt=F_PCT); r += 1
put(wv, r, "v_roes", "Sustainable ROE (average 2027E-28E)", "%", {"C": f"=AVERAGE(C{r-2},C{r-1})"}, fmt=F_PCT, bold=True); r += 1
put(wv, r, "v_coe", "Cost of equity", "%", {"C": f"=Inputs!C{R['coe']}"}, fmt=F_PCT); r += 1
put(wv, r, "v_g", "Long-run growth", "%", {"C": f"=Inputs!C{R['g_pb']}"}, fmt=F_PCT); r += 1
put(wv, r, "v_pbfair", "Justified P/B = (ROE - g) / (COE - g)", "x", {"C": f"=(C{R['v_roes']}-C{R['v_g']})/(C{R['v_coe']}-C{R['v_g']})"}, fmt=F_X2, bold=True); r += 1
put(wv, r, "v_bv27", "BVPS end-2027E (post-placement)", "RMB", {"C": f"=IS!G{R['bvps']}"}, fmt=F_PS2); r += 1
put(wv, r, "v_pb_rmb", "Value per share", "RMB", {"C": f"=C{R['v_pbfair']}*C{R['v_bv27']}"}, fmt=F_PS2); r += 1
put(wv, r, "v_pb_hkd", "Value per H share", "HKD", {"C": f"=C{R['v_pb_rmb']}/Inputs!C{R['fx']}"}, fmt=F_PS2, bold=True); r += 1
r += 1
section(wv, r, "2) DCF on free cash flow to the firm: reference only, not weighted (valuation date 31-Dec-2026)"); r += 1
for c, y in zip("CDEF", ["2027E", "2028E", "2029E", "2030E"]):
    wv[f"{c}{r}"] = y; wv[f"{c}{r}"].font = BOLD; wv[f"{c}{r}"].alignment = Alignment(horizontal="right")
r += 1
mcols = dict(zip("CDEF", "GHIJ"))
put(wv, r, "d_t", "Discount period (years)", "", {"C": 1, "D": 2, "E": 3, "F": 4}, fmt='0'); r += 1
put(wv, r, "d_nopat", "EBIT x (1 - tax)", "RMB m", {c: f"=IS!{m}{R['ebit']}*(1-Inputs!{m}{R['tax']})" for c, m in mcols.items()}); r += 1
put(wv, r, "d_da", "+ D&A and impairment", "RMB m", {c: f"=IS!{m}{R['da']}+IS!{m}{R['impn']}" for c, m in mcols.items()}); r += 1
put(wv, r, "d_capex", "- Capex", "RMB m", {c: f"=-Inputs!{m}{R['capex']}" for c, m in mcols.items()}); r += 1
put(wv, r, "d_wc", "- Increase in receivables", "RMB m", {c: f"=-Inputs!{m}{R['d_rec']}" for c, m in mcols.items()}); r += 1
put(wv, r, "d_fcff", "FCFF", "RMB m", {c: f"=SUM({c}{r-4}:{c}{r-1})" for c in "CDEF"}, bold=True, line=True); r += 1
put(wv, r, "d_wacc", "WACC", "%", {"C": f"=Inputs!C{R['wacc']}"}, fmt=F_PCT); r += 1
put(wv, r, "d_gt", "Terminal growth", "%", {"C": f"=Inputs!C{R['g_dcf']}"}, fmt=F_PCT); r += 1
put(wv, r, "d_pv", "PV of FCFF 2027E-30E", "RMB m", {"C": f"=SUMPRODUCT(C{R['d_fcff']}:F{R['d_fcff']}/(1+C{R['d_wacc']})^C{R['d_t']}:F{R['d_t']})"}); r += 1
put(wv, r, "d_tv", "PV of terminal value", "RMB m", {"C": f"=F{R['d_fcff']}*(1+C{R['d_gt']})/(C{R['d_wacc']}-C{R['d_gt']})/(1+C{R['d_wacc']})^F{R['d_t']}"}); r += 1
put(wv, r, "d_ev", "Enterprise value", "RMB m", {"C": f"=C{R['d_pv']}+C{R['d_tv']}"}, bold=True); r += 1
put(wv, r, "d_tvpct", "Terminal value share of EV", "%", {"C": f"=C{R['d_tv']}/C{R['d_ev']}"}, fmt=F_PCT); r += 1
put(wv, r, "d_nd", "- Net debt end-2026E (incl. leases)", "RMB m", {"C": f"=-BS!F{R['nd']}"}); r += 1
put(wv, r, "d_nci", "- Non-controlling interests (book, end-2026E)", "RMB m", {"C": f"=-BS!F{R['nci']}"}); r += 1
put(wv, r, "d_assoc", "+ Associates and JVs (book)", "RMB m", {"C": f"=BS!F{R['inv_a']}"}); r += 1
put(wv, r, "d_raise", "+ Placement proceeds (2027E)", "RMB m", {"C": f"=Inputs!G{R['raise']}"}); r += 1
put(wv, r, "d_eq", "Equity value", "RMB m", {"C": f"=SUM(C{R['d_ev']},C{R['d_nd']}:C{R['d_raise']})"}, bold=True, line=True); r += 1
put(wv, r, "d_sh", "Shares, post-placement", "m", {"C": f"=IS!G{R['sh_end']}"}, fmt='#,##0.0'); r += 1
put(wv, r, "d_rmb", "Value per share", "RMB", {"C": f"=C{R['d_eq']}/C{R['d_sh']}"}, fmt=F_PS2); r += 1
put(wv, r, "d_hkd", "Value per H share", "HKD", {"C": f"=C{R['d_rmb']}/Inputs!C{R['fx']}"}, fmt=F_PS2, bold=True); r += 1
put(wv, r, "d_impl", "WACC implied by the current H-share price (base g)", "%", {"C": "=INDEX(Sensitivity!$B$41:$B$141,MATCH(Inputs!$C$%d,Sensitivity!$C$41:$C$141,-1))" % R['px_h']}, fmt='0.00%',
    src="Highest WACC on the 0.05% grid (Sensitivity tab rows 41-141) at which the DCF value is at least the H-share price."); r += 1
put(wv, r, "d_zero", "Highest WACC at which the DCF equity value is positive (base g)", "%", {"C": "=INDEX(Sensitivity!$B$41:$B$141,MATCH(0,Sensitivity!$C$41:$C$141,-1))"}, fmt='0.00%',
    src="Same 0.05% grid; value is the last grid point with a positive equity value."); r += 1
r += 1
section(wv, r, "3) Peer multiples"); r += 1
put(wv, r, "p_pbm", "Peer median P/B (HK-listed China renewables + IPPs)", "x", {"C": f"=Comps!U{R['cp_med']}"}, fmt=F_X2); r += 1
put(wv, r, "p_bv26", "BVPS end-2026E", "RMB", {"C": f"=IS!F{R['bvps']}"}, fmt=F_PS2); r += 1
put(wv, r, "p_pb_hkd", "Value per H share (peer P/B)", "HKD", {"C": f"=C{R['p_pbm']}*C{R['p_bv26']}/Inputs!C{R['fx']}"}, fmt=F_PS2, bold=True); r += 1
put(wv, r, "p_pem", "Peer median P/E (LTM)", "x", {"C": f"=Comps!Q{R['cp_med']}"}, fmt=F_X); r += 1
put(wv, r, "p_eps", "EPS 2026E", "RMB", {"C": f"=IS!F{R['eps']}"}, fmt=F_PS); r += 1
put(wv, r, "p_pe_hkd", "Value per H share (peer P/E)", "HKD", {"C": f"=C{R['p_pem']}*C{R['p_eps']}/Inputs!C{R['fx']}"}, fmt=F_PS2, bold=True); r += 1
r += 1
section(wv, r, "4) Reference: what an income buyer would pay"); r += 1
put(wv, r, "y_dps", "DPS 2027E", "RMB", {"C": f"=IS!G{R['dps']}"}, fmt=F_PS); r += 1
put(wv, r, "y_req", "Required gross yield", "%", {"C": f"=Inputs!C{R['req_yld']}"}, fmt=F_PCT); r += 1
put(wv, r, "y_hkd", "Yield-implied value per H share (not weighted)", "HKD", {"C": f"=C{R['y_dps']}/C{R['y_req']}/Inputs!C{R['fx']}"}, fmt=F_PS2, bold=True); r += 1
r += 1
section(wv, r, "Price target"); r += 1
put(wv, r, "pt_raw", "Weighted value per H share", "HKD", {"C": f"=Inputs!C{R['w_pb']}*C{R['v_pb_hkd']}+Inputs!C{R['w_dcf']}*C{R['d_hkd']}+Inputs!C{R['w_ppb']}*C{R['p_pb_hkd']}+Inputs!C{R['w_ppe']}*C{R['p_pe_hkd']}"}, fmt=F_PS2); r += 1
put(wv, r, "pt", "12-month price target (rounded to HK$0.05)", "HKD", {"C": f"=ROUND(C{R['pt_raw']}*20,0)/20"}, fmt='0.00', bold=True); r += 1
put(wv, r, "pt_up", "Upside to target", "%", {"C": f"=C{R['pt']}/Inputs!C{R['px_h']}-1"}, fmt=F_PCT); r += 1
put(wv, r, "pt_yld", "Prospective gross dividend yield (FY26E DPS)", "%", {"C": f"=IS!F{R['dps']}/Inputs!C{R['fx']}/Inputs!C{R['px_h']}"}, fmt=F_PCT); r += 1
put(wv, r, "pt_tsr", "Expected total return (upside + yield)", "%", {"C": f"=C{R['pt_up']}+C{R['pt_yld']}"}, fmt=F_PCT, bold=True); r += 1
put(wv, r, "rating", "Rating (Buy > +15% TSR; Sell < -10%; else Hold)", "", {"C": f'=IF(C{R["pt_tsr"]}>0.15,"BUY",IF(C{R["pt_tsr"]}<-0.1,"SELL","HOLD"))'}, fmt='@', bold=True); r += 1
put(wv, r, "pt_pb", "Implied P/B at target (end-2026E book)", "x", {"C": f"=C{R['pt']}*Inputs!C{R['fx']}/IS!F{R['bvps']}"}, fmt=F_X2); r += 1
put(wv, r, "pt_pe", "Implied P/E at target (2027E)", "x", {"C": f"=C{R['pt']}*Inputs!C{R['fx']}/IS!G{R['eps']}"}, fmt=F_X); r += 1
r += 1
section(wv, r, "Football field (HKD per H share)"); r += 1
for c, h in zip("BCDE", ["Low", "Base", "High", "Range basis"]):
    wv[f"{c}{r}"] = h; wv[f"{c}{r}"].font = BOLD
r += 1
ff = [
    ("ff_pb", "P/B-ROE", f"=(C{R['v_roes']}-C{R['v_g']})/(C{R['v_coe']}+0.01-C{R['v_g']})*C{R['v_bv27']}/Inputs!C{R['fx']}", f"=C{R['v_pb_hkd']}", f"=(C{R['v_roes']}-C{R['v_g']})/(C{R['v_coe']}-0.01-C{R['v_g']})*C{R['v_bv27']}/Inputs!C{R['fx']}", "COE +/- 1pp"),
    ("ff_dcf", "DCF, reference only", "=Sensitivity!E9", f"=C{R['d_hkd']}", "=Sensitivity!E6", "WACC +0.5pp / base / -1.0pp at base g"),
    ("ff_ppb", "Peer P/B", f"=Comps!U{R['cp_med']+1}*C{R['p_bv26']}/Inputs!C{R['fx']}", f"=C{R['p_pb_hkd']}", f"=Comps!U{R['cp_med']-1}*C{R['p_bv26']}/Inputs!C{R['fx']}", "Peer 25th-75th percentile"),
    ("ff_ppe", "Peer P/E", f"=Comps!Q{R['cp_med']+1}*C{R['p_eps']}/Inputs!C{R['fx']}", f"=C{R['p_pe_hkd']}", f"=Comps!Q{R['cp_med']-1}*C{R['p_eps']}/Inputs!C{R['fx']}", "Peer 25th-75th percentile"),
    ("ff_yld", "Yield-implied (reference)", f"=C{R['y_dps']}/(C{R['y_req']}+0.01)/Inputs!C{R['fx']}", f"=C{R['y_hkd']}", f"=C{R['y_dps']}/(C{R['y_req']}-0.01)/Inputs!C{R['fx']}", "Required yield +1pp / base / -1pp"),
    ("ff_52w", "52-week trading range", 4.905, "=Inputs!C" + str(R['px_h']), 8.57, "IBKR 52-week low / high"),
]
for key, lab, lo, base, hi, basis in ff:
    R[key] = r
    wv.cell(row=r, column=1, value=lab).font = BLACK
    for c, v in zip("BCD", [lo, base, hi]):
        wv[f"{c}{r}"] = v; wv[f"{c}{r}"].number_format = F_PS2
        wv[f"{c}{r}"].font = BLUE if not (isinstance(v, str) and v.startswith("=")) else BLACK
    wv[f"E{r}"] = basis; wv[f"E{r}"].font = GREY
    r += 1

# =====================================================================================
# SENSITIVITY
# =====================================================================================
wsn = wb.create_sheet("Sensitivity")
title(wsn, "Sensitivities", "Each cell recomputes the valuation in closed form from model rows; no data tables needed.")
setw(wsn, {"A": 34, "B": 10, "C": 10, "D": 10, "E": 10, "F": 10, "G": 10, "H": 3, "K": 50})
# DCF: WACC rows x g cols
wsn["A3"] = "DCF value per H share (HKD): WACC (rows) x terminal growth (columns)"; wsn["A3"].font = BOLD
gs = [0.0, 0.005, 0.01, 0.015, 0.02]
wsn["B4"] = "WACC \\ g"; wsn["B4"].font = BOLD
for j, g in enumerate(gs):
    col = get_column_letter(3 + j)
    wsn[f"{col}4"] = f"=Inputs!$C${R['g_dcf']}+({round(g - 0.01, 4)})"; wsn[f"{col}4"].number_format = F_PCT; wsn[f"{col}4"].font = BOLD
for i, dw in enumerate([-0.005, -0.0025, 0.0, 0.0025, 0.005]):
    rr = 5 + i if i != 2 else 6
for i, dw in enumerate([-0.005, 0.0, 0.005]):
    pass
waccs = [-0.015, -0.01, -0.005, 0.0, 0.005]
for i, dw in enumerate(waccs):
    rr = 5 + i
    wsn[f"B{rr}"] = f"=Inputs!$C${R['wacc']}+({dw})"; wsn[f"B{rr}"].number_format = F_PCT; wsn[f"B{rr}"].font = BOLD
    for j in range(len(gs)):
        col = get_column_letter(3 + j)
        V = "Valuation!"
        fcff = f"{V}$C${R['d_fcff']}:$F${R['d_fcff']}"
        tt = f"{V}$C${R['d_t']}:$F${R['d_t']}"
        f = (f"=(SUMPRODUCT({fcff}/(1+$B{rr})^{tt})+{V}$F${R['d_fcff']}*(1+{col}$4)/($B{rr}-{col}$4)/(1+$B{rr})^4"
             f"+{V}$C${R['d_nd']}+{V}$C${R['d_nci']}+{V}$C${R['d_assoc']}+{V}$C${R['d_raise']})/{V}$C${R['d_sh']}/Inputs!$C${R['fx']}")
        wsn[f"{col}{rr}"] = f; wsn[f"{col}{rr}"].number_format = F_PS2
# note: football field uses D5 (WACC-0.5pp, base g) and D7? fix below
# P/B-ROE: COE rows x ROE cols
wsn["A12"] = "P/B-ROE value per H share (HKD): cost of equity (rows) x sustainable ROE (columns)"; wsn["A12"].font = BOLD
wsn["B13"] = "COE \\ ROE"; wsn["B13"].font = BOLD
roes = [-0.01, -0.005, 0.0, 0.005, 0.01]
for j, dr in enumerate(roes):
    col = get_column_letter(3 + j)
    wsn[f"{col}13"] = f"=Valuation!$C${R['v_roes']}+({dr})"; wsn[f"{col}13"].number_format = F_PCT; wsn[f"{col}13"].font = BOLD
for i, dc in enumerate([-0.01, -0.005, 0.0, 0.005, 0.01]):
    rr = 14 + i
    wsn[f"B{rr}"] = f"=Inputs!$C${R['coe']}+({dc})"; wsn[f"B{rr}"].number_format = F_PCT; wsn[f"B{rr}"].font = BOLD
    for j in range(5):
        col = get_column_letter(3 + j)
        wsn[f"{col}{rr}"] = f"=({col}$13-Inputs!$C${R['g_pb']})/($B{rr}-Inputs!$C${R['g_pb']})*Valuation!$C${R['v_bv27']}/Inputs!$C${R['fx']}"
        wsn[f"{col}{rr}"].number_format = F_PS2
# EPS 2027E sensitivity: wind hours delta x wind price delta
wsn["A21"] = "EPS 2027E (RMB): change in wind hours (rows) x change in wind revenue/MWh (columns)"; wsn["A21"].font = BOLD
wsn["B22"] = "Hours \\ Price"; wsn["B22"].font = BOLD
pxs = [-0.04, -0.02, 0.0, 0.02, 0.04]
hrs = [-100, -50, 0, 50, 100]
for j, dp in enumerate(pxs):
    col = get_column_letter(3 + j)
    wsn[f"{col}22"] = dp; wsn[f"{col}22"].number_format = F_PCT; wsn[f"{col}22"].font = BOLDBLUE
for i, dh in enumerate(hrs):
    rr = 23 + i
    wsn[f"B{rr}"] = dh; wsn[f"B{rr}"].number_format = '+#,##0;-#,##0;0'; wsn[f"B{rr}"].font = BOLDBLUE
    for j in range(5):
        col = get_column_letter(3 + j)
        # delta wind revenue = (gen + avgcap*dh/1000) * px*(1+dp) - gen*px ; flows through other opex %, tax and NCI
        gen = f"Operations!$G${R['wgen']}"; cap = f"Operations!$G${R['awcap']}"; px = f"Operations!$G${R['wpx']}"
        drev = f"(({gen}+{cap}*$B{rr}/1000)*{px}*(1+{col}$22)-{gen}*{px})/1000"
        f = (f"=(IS!$G${R['npa']}+{drev}*(1-Inputs!$G${R['oox_pct']})*(1-Inputs!$G${R['tax']})*(1-Inputs!$G${R['nci_pct']}))/IS!$G${R['sh_avg']}")
        wsn[f"{col}{rr}"] = f; wsn[f"{col}{rr}"].number_format = F_PS
wsn["A29"] = "Rule of thumb from the grid: every 50 hours of wind utilisation or 2% of wind price moves 2027E EPS by roughly the amounts shown in the adjacent cells."; wsn["A29"].font = GREY
wsn["A31"] = "Input cells in this tab (blue) are the grid offsets only; all model drivers stay on Inputs."; wsn["A31"].font = GREY

# fix football-field DCF references to the 0.5pp rows (row 5 = -0.5pp, row 9 = +0.5pp) at base g (column E)
wv[f"B{R['ff_dcf']}"] = "=Sensitivity!E9"
wv[f"D{R['ff_dcf']}"] = "=Sensitivity!E6"
# implied-WACC helper grid: DCF value per H share at base terminal growth, WACC 3.00% to 8.00% in 0.05% steps
wsn["A39"] = "Helper: DCF value per H share by WACC at base terminal growth (used to solve the implied WACC on the Valuation tab)"; wsn["A39"].font = BOLD
wsn["B40"] = "WACC"; wsn["C40"] = "Value (HKD)"; wsn["B40"].font = BOLD; wsn["C40"].font = BOLD
V = "Valuation!"
for i in range(101):
    rr = 41 + i
    wsn[f"B{rr}"] = 0.03 + 0.0005 * i; wsn[f"B{rr}"].number_format = '0.00%'; wsn[f"B{rr}"].font = BLUE
    wsn[f"C{rr}"] = (f"=(SUMPRODUCT({V}$C${R['d_fcff']}:$F${R['d_fcff']}/(1+B{rr})^{V}$C${R['d_t']}:$F${R['d_t']})+{V}$F${R['d_fcff']}*(1+Inputs!$C${R['g_dcf']})/(B{rr}-Inputs!$C${R['g_dcf']})/(1+B{rr})^4"
                     f"+{V}$C${R['d_nd']}+{V}$C${R['d_nci']}+{V}$C${R['d_assoc']}+{V}$C${R['d_raise']})/{V}$C${R['d_sh']}/Inputs!$C${R['fx']}")
    wsn[f"C{rr}"].number_format = F_PS2

# =====================================================================================
# SCENARIOS (snapshot)
# =====================================================================================
wsc = wb.create_sheet("Scenarios")
title(wsc, "Scenario comparison", "Driver rows link to Inputs. Output rows are a snapshot of model results run with the switch at 1, 2 and 3 (grey fill). Re-run build script to refresh.")
setw(wsc, {"A": 50, "B": 12, "C": 12, "D": 12, "E": 12, "F": 3, "G": 60})
for c, h in zip("ABCDE", ["Driver / output", "Unit", "Base", "Bull", "Bear"]):
    wsc[f"{c}4"] = h; wsc[f"{c}4"].font = HDR; wsc[f"{c}4"].fill = HDRFILL
rr = 5
drv = [("Wind additions 2027E-30E, p.a.", "MW", "wind_add", "G", F_M), ("Solar additions 2027E-30E, p.a.", "MW", "solar_add", "G", F_M),
       ("Wind hours 2027E (model basis)", "hours", "wind_hrs", "G", F_M), ("Wind revenue/MWh 2027E y/y", "%", "wind_px_g", "G", F_PCT),
       ("Wind revenue/MWh 2028E y/y", "%", "wind_px_g", "H", F_PCT), ("Solar revenue/MWh 2027E y/y", "%", "solar_px_g", "G", F_PCT),
       ("Capex 2027E", "RMB m", "capex", "G", F_M), ("Impairment 2027E", "RMB m", "imp", "G", F_M),
       ("Receivables change 2027E", "RMB m", "d_rec", "G", F_M), ("Payout 2028E", "%", "payout", "H", F_PCT)]
wsc.cell(row=rr, column=1, value="Drivers").font = BOLD; rr += 1
for lab, u, key, col, fmt in drv:
    wsc.cell(row=rr, column=1, value=lab); wsc.cell(row=rr, column=2, value=u).font = GREY
    for c, nm in zip("CDE", ["base", "bull", "bear"]):
        wsc[f"{c}{rr}"] = f"=Inputs!{col}{R[f'{key}_{nm}']}"; wsc[f"{c}{rr}"].number_format = fmt; wsc[f"{c}{rr}"].font = GREEN
    rr += 1
rr += 1
wsc.cell(row=rr, column=1, value="Outputs (snapshot)").font = BOLD; rr += 1
OUTS = [("Revenue 2027E", "RMB m", "IS", "G", "rev", F_M), ("Revenue 2028E", "RMB m", "IS", "H", "rev", F_M),
        ("Attributable profit 2026E", "RMB m", "IS", "F", "npa", F_M), ("Attributable profit 2027E", "RMB m", "IS", "G", "npa", F_M), ("Attributable profit 2028E", "RMB m", "IS", "H", "npa", F_M),
        ("EPS 2027E", "RMB", "IS", "G", "eps", F_PS), ("EPS 2028E", "RMB", "IS", "H", "eps", F_PS), ("DPS 2027E", "RMB", "IS", "G", "dps", F_PS), ("DPS 2028E", "RMB", "IS", "H", "dps", F_PS),
        ("ROE 2028E", "%", "IS", "H", "roe", F_PCT), ("Net debt / EBITDA 2028E", "x", "BS", "H", "nd_ebitda", F_X), ("Net gearing 2028E", "%", "BS", "H", "gear", F_PCT),
        ("P/B-ROE value per H share", "HKD", "Valuation", "C", "v_pb_hkd", F_PS2), ("DCF value per H share", "HKD", "Valuation", "C", "d_hkd", F_PS2),
        ("Weighted value per H share", "HKD", "Valuation", "C", "pt_raw", F_PS2), ("Gross yield on 2027E DPS at current price", "%", None, None, "yld27", F_PCT)]
R["sc_out0"] = rr
for lab, u, sh, col, key, fmt in OUTS:
    wsc.cell(row=rr, column=1, value=lab); wsc.cell(row=rr, column=2, value=u).font = GREY
    for c, nm in zip("CDE", ["1", "2", "3"]):
        v = SNAP[nm].get(lab) if SNAP else None
        wsc[f"{c}{rr}"] = v; wsc[f"{c}{rr}"].number_format = fmt; wsc[f"{c}{rr}"].fill = SNAPFILL; wsc[f"{c}{rr}"].font = BLACK
    R[f"sc_{lab}"] = rr
    rr += 1
wsc.cell(row=rr + 1, column=1, value="Snapshot taken on 26-Nov-2026 with market data as on Inputs. Checks tab confirms the Base column equals the live model when the switch is 1.").font = GREY
SC_OUTS = OUTS

# =====================================================================================
# CHECKS
# =====================================================================================
wk = wb.create_sheet("Checks")
title(wk, "Model checks", "All should read TRUE.")
setw(wk, {"A": 70, "B": 12, "C": 60})
checks = [
    ("Balance sheet balances, all years", f"=SUMPRODUCT(ABS(BS!C{R['bal']}:J{R['bal']}))<1"),
    ("Closing cash in CF equals BS cash, projections", f"=SUMPRODUCT(ABS(CF!F{R['cf_end']}:J{R['cf_end']}-BS!F{R['cash']}:J{R['cash']}))<1"),
    ("Reported FY25 operating profit reproduced (10,573.9)", f"=ABS(IS!E{R['ebit']}-10573.86)<1"),
    ("Reported FY24 operating profit reproduced (12,646.1)", f"=ABS(IS!D{R['ebit']}-12646.065)<1"),
    ("Reported FY25 attributable profit reproduced (4,637.9)", f"=ABS(IS!E{R['npa']}-4637.935)<1"),
    ("Reported FY25 total assets reproduced (265,076.9)", f"=ABS(BS!E{R['ta']}-265076.928)<1"),
    ("Reported FY24 total assets reproduced (257,929.8)", f"=ABS(BS!D{R['ta']}-257929.765)<1"),
    ("Reported FY23 total assets reproduced (238,262.5)", f"=ABS(BS!C{R['ta']}-238262.529)<1"),
    ("FY25 capacity reproduced (45,994.29 MW)", f"=ABS(Operations!E{R['tcap']}-45994.29)<0.1"),
    ("FY25 segment revenue sums to reported", f"=ABS(IS!E{R['wrev']}+IS!E{R['srev']}+IS!E{R['orev']}-IS!E{R['rev']})<1"),
    ("FY26E needs Q4 profit consistent with history (Q4 2026E attributable between -500 and +1,500)", f"=AND(Interim!I{R['q_npa']}>-500,Interim!I{R['q_npa']}<1500)"),
    ("Scenario weights sum to 100%", f"=ABS(Inputs!C{R['w_pb']}+Inputs!C{R['w_dcf']}+Inputs!C{R['w_ppb']}+Inputs!C{R['w_ppe']}-1)<0.0001"),
    ("WACC above terminal growth", f"=Inputs!C{R['wacc']}>Inputs!C{R['g_dcf']}"),
    ("Scenario snapshot Base EPS 2027E equals live model (switch = 1)", f"=IF(Inputs!C{R['switch']}=1,ABS(Scenarios!C{R['sc_EPS 2027E']}-IS!G{R['eps']})<0.0005,TRUE)"),
]
for i, (lab, f) in enumerate(checks):
    wk.cell(row=4 + i, column=1, value=lab)
    wk.cell(row=4 + i, column=2, value=f)
wk.cell(row=4 + len(checks) + 1, column=1, value="All checks pass").font = BOLD
wk.cell(row=4 + len(checks) + 1, column=2, value=f"=AND(B4:B{3 + len(checks)})").font = BOLD
R["chk_all"] = 4 + len(checks) + 1

# =====================================================================================
# SOURCES
# =====================================================================================
wsrc = wb.create_sheet("Sources")
title(wsrc, "Sources and as-of dates")
setw(wsrc, {"A": 60, "B": 16, "C": 90})
srcs = [
    ("China Longyuan 2025 Annual Report (IFRS)", "8-Apr-2026", "https://www.hkexnews.hk/listedco/listconews/sehk/2026/0408/2026040802276.pdf"),
    ("China Longyuan 2026 Interim Report / results", "27-Aug-2026", "https://www.hkexnews.hk/listedco/listconews/sehk/2026/0827/2026082702125.pdf"),
    ("China Longyuan unaudited results, nine months to 30-Sep-2026", "29-Oct-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1029/2026102901709.pdf"),
    ("China Longyuan power generation, October 2026", "9-Nov-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1109/2026110900947.pdf"),
    ("China Longyuan EGM circular: A-share placement validity extension", "23-Nov-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1123/2026112300670.pdf"),
    ("China Longyuan results announcement FY2024 (FY23 restated)", "28-Mar-2025", "https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0328/2025032804484.pdf"),
    ("China Longyuan 2025-2027 Cash Dividend Plan", "28-Mar-2025", "https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0328/2025032804738.pdf"),
    ("China Longyuan 2024 Annual Report (FY23 cash flow)", "25-Apr-2025", "https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0425/2025042502253.pdf"),
    ("Peer FY2025 results and 1H2026 interim announcements (HK-listed)", "Feb-Aug 2026", "HKEXnews filings for 1798, 579, 3868, 182, 2380, 836, 902, 1071, 1816, 2, 6 (links on report appendix)"),
    ("Yangtze Power FY25 annual report / 1H26 summary", "Apr / Aug 2026", "LSE RNS (CYPC); Sina Finance / Gelonghui summaries of 1H26 report"),
    ("Three Gorges Renewables FY25 / 1H26", "Apr / Aug 2026", "Sina Finance; Changjiang Securities note summary (secondary)"),
    ("China National Nuclear Power FY25", "Apr 2026", "Soochow Securities / CNStock summaries (secondary)"),
    ("Share prices, 52-week ranges", "26-Nov-2026", "Interactive Brokers market data (HK realtime, A-shares delayed)"),
    ("FX HKD/CNY", "25-Nov-2026", "ECB reference rate via api.frankfurter.app"),
    ("Jiangyin Sulong disposal: announcements", "27-Jun / 23-Aug-2024", "https://www1.hkexnews.hk/listedco/listconews/sehk/2024/0823/2024082301900.pdf"),
    ("Longyuan results announcements FY2019-FY2023 (coal segment history)", "Mar 2020-Mar 2024", "HKEXnews, stock code 00916"),
    ("Hong Kong and China Gas FY25 / 1H26 results", "20-Mar / 18-Aug-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0818/2026081800365.pdf"),
    ("Longyuan consensus estimates", "26-Nov-2026", "LinqAlpha export supplied by the reader (CSV); means of broker estimates, 14 EPS estimates for FY26-27"),
]
for i, h in enumerate(["Document", "Date", "Location"]):
    c = wsrc.cell(row=3, column=1 + i, value=h); c.font = HDR; c.fill = HDRFILL
for i, (a, b, c_) in enumerate(srcs):
    wsrc.cell(row=4 + i, column=1, value=a); wsrc.cell(row=4 + i, column=2, value=b); wsrc.cell(row=4 + i, column=3, value=c_)

# =====================================================================================
# COVER
# =====================================================================================
wcv = wb.create_sheet("Cover", 0)
title(wcv, "China Longyuan Power Group (916 HK / 001289 CH): earnings model", "Initiation model. RMB m unless stated. Built 26-Nov-2026 from HKEXnews filings and IBKR market data.")
setw(wcv, {"A": 44, "B": 14, "C": 14, "D": 14, "E": 14, "F": 14, "G": 3, "H": 60})
cv = [
    ("Rating", f"=Valuation!C{R['rating']}", '@'), ("12-month price target (HKD)", f"=Valuation!C{R['pt']}", '0.00'),
    ("H-share price (HKD)", f"=Inputs!C{R['px_h']}", '0.000'), ("Price date", f"=Inputs!C{R['pxdate']}", '@'),
    ("Upside to target", f"=Valuation!C{R['pt_up']}", F_PCT), ("Expected total return", f"=Valuation!C{R['pt_tsr']}", F_PCT),
    ("Active scenario", f"=Inputs!C{R['scen_name']}", '@'), ("A/H premium", f"=Inputs!C{R['px_a']}/(Inputs!C{R['px_h']}*Inputs!C{R['fx']})-1", F_PCT),
    ("Market cap, H-price basis (HKD m)", f"=Inputs!C{R['px_h']}*Inputs!C{R['sh_tot']}", F_M),
    ("Market cap, A at A price + H at H price (RMB m)", f"=Inputs!C{R['px_a']}*Inputs!C{R['sh_a']}+Inputs!C{R['px_h']}*Inputs!C{R['fx']}*Inputs!C{R['sh_h']}", F_M),
    ("Model checks", f"=IF(Checks!B{R['chk_all']},\"All pass\",\"CHECK FAILURES\")", '@'),
]
for i, (lab, f, fmt) in enumerate(cv):
    wcv.cell(row=4 + i, column=1, value=lab).font = BOLD if i < 2 else BLACK
    c = wcv.cell(row=4 + i, column=2, value=f); c.number_format = fmt; c.font = GREEN
rr = 4 + len(cv) + 1
for i, h in enumerate(["Key figures", "2025A", "2026E", "2027E", "2028E"]):
    c = wcv.cell(row=rr, column=1 + i, value=h); c.font = HDR; c.fill = HDRFILL
keyf = [("Revenue", "IS", "rev", F_M), ("EBITDA", "IS", "ebitda", F_M), ("Attributable profit", "IS", "npa", F_M), ("EPS (RMB)", "IS", "eps", F_PS),
        ("EPS growth", "IS", "eps_g", F_PCT), ("DPS (RMB)", "IS", "dps", F_PS), ("BVPS (RMB)", "IS", "bvps", F_PS2), ("ROE", "IS", "roe", F_PCT),
        ("Net debt / EBITDA", "BS", "nd_ebitda", F_X), ("Free cash flow", "CF", "fcf", F_M)]
for k, (lab, sh, key, fmt) in enumerate(keyf):
    r2 = rr + 1 + k
    wcv.cell(row=r2, column=1, value=lab)
    for c, m in zip("BCDE", "EFGH"):
        wcv[f"{c}{r2}"] = f"={sh}!{m}{R[key]}"; wcv[f"{c}{r2}"].number_format = fmt; wcv[f"{c}{r2}"].font = GREEN
rr = rr + len(keyf) + 2
for i, h in enumerate(["Valuation at current price (H)", "2025A", "2026E", "2027E", "2028E"]):
    c = wcv.cell(row=rr, column=1 + i, value=h); c.font = HDR; c.fill = HDRFILL
vrows = [("P/E", lambda m: f"=Inputs!$C${R['px_h']}*Inputs!$C${R['fx']}/IS!{m}{R['eps']}", F_X),
         ("P/B", lambda m: f"=Inputs!$C${R['px_h']}*Inputs!$C${R['fx']}/IS!{m}{R['bvps']}", F_X2),
         ("Gross dividend yield", lambda m: f"=IS!{m}{R['dps']}/Inputs!$C${R['fx']}/Inputs!$C${R['px_h']}", F_PCT),
         ("Net dividend yield (after 10% WHT)", lambda m: f"=IS!{m}{R['dps']}/Inputs!$C${R['fx']}/Inputs!$C${R['px_h']}*(1-Inputs!$C${R['wht']})", F_PCT)]
for k, (lab, fn, fmt) in enumerate(vrows):
    r2 = rr + 1 + k
    wcv.cell(row=r2, column=1, value=lab)
    for c, m in zip("BCDE", "EFGH"):
        wcv[f"{c}{r2}"] = fn(m); wcv[f"{c}{r2}"].number_format = fmt
rr = rr + len(vrows) + 2
for i, h in enumerate(["Versus consensus", "", "2026E", "2027E", "2028E"]):
    c = wcv.cell(row=rr, column=1 + i, value=h); c.font = HDR; c.fill = HDRFILL
crows = [("Consensus EPS (RMB)", "c_eps", F_PS), ("Our EPS vs consensus", "x_eps", F_PCT), ("Consensus DPS (RMB)", "c_dps", F_PS), ("Our DPS vs consensus", "x_dps", F_PCT),
         ("Number of EPS estimates", "c_n", '0')]
for k, (lab, key, fmt) in enumerate(crows):
    r2 = rr + 1 + k
    wcv.cell(row=r2, column=1, value=lab)
    for c, m in zip("CDE", "FGH"):
        wcv[f"{c}{r2}"] = f"=Consensus!{m}{R[key]}"; wcv[f"{c}{r2}"].number_format = fmt; wcv[f"{c}{r2}"].font = GREEN
r2 = rr + 1 + len(crows)
wcv.cell(row=r2, column=1, value="P/E on consensus EPS (H price)")
for c, m in zip("CDE", "FGH"):
    wcv[f"{c}{r2}"] = f"=Inputs!$C${R['px_h']}*Inputs!$C${R['fx']}/Consensus!{m}{R['c_eps']}"; wcv[f"{c}{r2}"].number_format = F_X
rr = r2 + 2
legend = ["Colour code: blue = hardcoded input; black = formula; green = link to another tab; yellow fill = key lever; grey fill = pasted scenario snapshot.",
          "To run a scenario: change Inputs!C11 (1 Base, 2 Bull, 3 Bear). Everything else recalculates.",
          "Tabs: Inputs > Operations > IS > BS > CF > Interim > Comps > Consensus > Coal exit > Valuation > Sensitivity > Scenarios > Checks > Sources.",
          "Readiness: review-ready. Reported figures are from filings; prices are intraday 26-Nov-2026; Longyuan consensus is a LinqAlpha export supplied by the reader (26-Nov-2026) with no estimate dates; peers have no consensus, so peer multiples are on reported figures."]
for k, t in enumerate(legend):
    wcv.cell(row=rr + k, column=1, value=t).font = GREY

# placeholders in format strings {wrev},{srev},{nfa},{borr},{se},{cf_end},{cf_debt},{cf_div},{cf_ncidiv}
for wsx in wb.worksheets:
    for row in wsx.iter_rows():
        for cell in row:
            if isinstance(cell.value, str) and "{" in cell.value and cell.value.startswith("="):
                cell.value = cell.value.format(**R)

# default font everywhere for unstyled cells
for wsx in wb.worksheets:
    for row in wsx.iter_rows():
        for cell in row:
            if cell.font is None or cell.font.name != FONT:
                f = cell.font
                cell.font = Font(name=FONT, size=f.size or 10, bold=f.bold, italic=f.italic, color=f.color)
    wsx.sheet_view.showGridLines = False

wb.save(OUT)
json.dump({k: v for k, v in R.items()}, open(OUT + ".rows.json", "w"))
print("saved", OUT)

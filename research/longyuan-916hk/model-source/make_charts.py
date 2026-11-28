import json, datetime, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from openpyxl import load_workbook
from px916 import CLOSE, START
from comps_data import peers, HKD_CNY

MODEL = sys.argv[1]
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
R = json.load(open("final.rows.json"))
wb = load_workbook(MODEL, data_only=True)
snap = json.load(open("snap.json"))

C1, C2, C3 = "#257de0", "#f47230", "#00b894"   # validated categorical slots 1-3
GREY = "#9c9c9c"; INK = "#191919"; INK2 = "#666666"; GRID = "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": "#bfbfbf", "axes.linewidth": 0.6,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "axes.titleweight": "bold",
                     "axes.titlesize": 10.5, "axes.titlecolor": INK, "legend.frameon": False, "legend.fontsize": 8.5, "text.parse_math": False})
YRS = ["2023A", "2024A", "2025A", "2026E", "2027E", "2028E", "2029E", "2030E"]
COLS = "CDEFGHIJ"

def g(sheet, key, cols=COLS):
    return [wb[sheet][f"{c}{R[key]}"].value for c in cols]

def finish(fig, ax, name, source, title=None):
    if title: ax.set_title(title, loc="left", pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color=GRID, linewidth=0.6); ax.set_axisbelow(True)
    fig.text(0.01, 0.01, "Source: " + source, fontsize=7, color=INK2, ha="left", va="bottom")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(os.path.join(OUT, name), dpi=250)
    plt.close(fig)

def est_shade(ax, n_hist=3, n=8):
    ax.axvspan(n_hist - 0.5, n - 0.5, color="#f4f4f4", zorder=0)
    ax.text(n - 0.6, ax.get_ylim()[1] * 0.97, "Forecast", fontsize=7.5, color=INK2, va="top", ha="right")

idx = list(range(8))
index = []

# 01 share price
dates = [datetime.date(2021, 11, 29) + datetime.timedelta(weeks=i) for i in range(len(CLOSE))]
fig, ax = plt.subplots(figsize=(7, 3.2))
ax.plot(dates, CLOSE, color=C1, lw=1.6)
pt = wb["Valuation"][f"C{R['pt']}"].value
ax.axhline(pt, color=C2, lw=1.2, ls="--"); ax.text(dates[3], pt + 0.25, f"Target HK${pt:.2f}", color=INK, fontsize=8)
ax.annotate(f"HK${CLOSE[-1]:.2f}", (dates[-1], CLOSE[-1]), xytext=(-40, -18), textcoords="offset points", fontsize=8, color=INK)
for d, lab in [(datetime.date(2022, 1, 24), "A-share listing\n(Jan-22)"), (datetime.date(2025, 1, 27), "Doc. 136\n(Jan-25)"), (datetime.date(2026, 3, 30), "FY25 profit\n-28%")]:
    ax.axvline(d, color=GREY, lw=0.6, ls=":"); ax.text(d, 2.6, lab, fontsize=7, color=INK2, ha="center", va="top", backgroundcolor="white")
ax.set_ylabel("HK$"); ax.set_ylim(0, 20)
finish(fig, ax, "chart_01_share_price.png", "Interactive Brokers weekly closes to 26-Nov-2026 (not dividend-adjusted).", "916 HK share price, 5 years")
index.append(("chart_01_share_price.png", "Share price, five years"))

# 02 capacity stack
w = [v / 1000 for v in g("Operations", "wcap")]; s = [v / 1000 for v in g("Operations", "scap")]; c = [v / 1000 for v in g("Operations", "ccap")]
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.bar(idx, w, color=C1, width=0.62, label="Wind", edgecolor="white", linewidth=1)
ax.bar(idx, s, bottom=w, color=C2, width=0.62, label="Solar", edgecolor="white", linewidth=1)
ax.bar(idx, c, bottom=[a + b for a, b in zip(w, s)], color=C3, width=0.62, label="Coal (sold 2024)", edgecolor="white", linewidth=1)
for i in idx:
    tot = w[i] + s[i] + c[i]; ax.text(i, tot + 0.8, f"{tot:.1f}", ha="center", fontsize=7.5, color=INK)
ax.set_xticks(idx, YRS); ax.set_ylabel("GW, year end"); ax.set_ylim(0, 75); est_shade(ax); ax.legend(loc="upper left", ncol=3)
finish(fig, ax, "chart_02_capacity_mix.png", "Company filings (2023A-25A); our estimates (2026E-30E).", "Consolidated installed capacity by technology")
index.append(("chart_02_capacity_mix.png", "Installed capacity by technology"))

# 03 revenue by segment
wr = [v / 1000 for v in g("IS", "wrev")]; sr = [v / 1000 for v in g("IS", "srev")]; orr = [v / 1000 for v in g("IS", "orev")]
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.bar(idx, wr, color=C1, width=0.62, label="Wind", edgecolor="white", linewidth=1)
ax.bar(idx, sr, bottom=wr, color=C2, width=0.62, label="Solar", edgecolor="white", linewidth=1)
ax.bar(idx, orr, bottom=[a + b for a, b in zip(wr, sr)], color=C3, width=0.62, label="Other", edgecolor="white", linewidth=1)
for i in idx:
    tot = wr[i] + sr[i] + orr[i]; ax.text(i, tot + 0.5, f"{tot:.1f}", ha="center", fontsize=7.5, color=INK)
    ax.text(i, wr[i] / 2, f"{wr[i]/tot:.0%}", ha="center", fontsize=7, color="white")
ax.set_xticks(idx, YRS); ax.set_ylabel("RMB bn"); ax.set_ylim(0, 42); est_shade(ax); ax.legend(loc="upper left", ncol=3)
finish(fig, ax, "chart_03_revenue_by_segment.png", "Company filings (continuing operations, restated); our estimates. Labels inside bars = wind share.", "Revenue by segment")
index.append(("chart_03_revenue_by_segment.png", "Revenue by segment (product)"))

# 04 generation by type
wg = [v / 1000 for v in g("Operations", "wgen")]; sg = [v / 1000 for v in g("Operations", "sgen")]
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.bar(idx, wg, color=C1, width=0.62, label="Wind", edgecolor="white", linewidth=1)
ax.bar(idx, sg, bottom=wg, color=C2, width=0.62, label="Solar", edgecolor="white", linewidth=1)
for i in idx:
    ax.text(i, wg[i] + sg[i] + 1.2, f"{wg[i]+sg[i]:.0f}", ha="center", fontsize=7.5, color=INK)
ax.set_xticks(idx, YRS); ax.set_ylabel("TWh"); ax.set_ylim(0, 120); est_shade(ax); ax.legend(loc="upper left", ncol=2)
finish(fig, ax, "chart_04_generation_mix.png", "Company filings; our estimates. Solar share rises from 7% (2023A) to 24% (2030E).", "Power generation by technology")
index.append(("chart_04_generation_mix.png", "Generation by technology (geography proxy: see text)"))

# 05 utilisation vs industry
lab = ["FY2024", "FY2025", "1H2025", "1H2026"]; lyc = [2190, 2052, 1102, 982]; ind = [2127, 1979, 1087, 917]
fig, ax = plt.subplots(figsize=(7, 3.2))
x = list(range(4))
ax.bar([i - 0.17 for i in x], lyc, width=0.32, color=C1, label="Longyuan", edgecolor="white")
ax.bar([i + 0.17 for i in x], ind, width=0.32, color=GREY, label="China grid-connected wind average", edgecolor="white")
for i in x:
    ax.text(i - 0.17, lyc[i] + 30, f"{lyc[i]:,}", ha="center", fontsize=7.5); ax.text(i + 0.17, ind[i] + 30, f"{ind[i]:,}", ha="center", fontsize=7.5)
ax.set_xticks(x, lab); ax.set_ylabel("Hours"); ax.set_ylim(0, 2600); ax.legend(loc="upper right")
finish(fig, ax, "chart_05_wind_hours_vs_industry.png", "Company annual/interim reports (industry: NEA/CEC as quoted by the company; FY24 industry = Longyuan less the 63h gap).", "Wind utilisation hours: above the industry, falling with it")
index.append(("chart_05_wind_hours_vs_industry.png", "Wind utilisation hours vs industry"))

# 06 realised price
wp = g("Operations", "wpx"); sp = g("Operations", "spx")
fig, ax = plt.subplots(figsize=(7, 3.2))
ax.plot(idx, wp, color=C1, lw=2, marker="o", ms=4, label="Wind"); ax.plot(idx, sp, color=C2, lw=2, marker="o", ms=4, label="Solar")
ax.text(7.1, wp[-1], "Wind", color=INK, fontsize=8, va="center"); ax.text(7.1, sp[-1], "Solar", color=INK, fontsize=8, va="center")
for i in (0, 1, 2, 3, 7):
    ax.text(i, wp[i] + 9, f"{wp[i]:.0f}", ha="center", fontsize=7.5); ax.text(i, sp[i] - 20, f"{sp[i]:.0f}", ha="center", fontsize=7.5)
ax.set_xticks(idx, YRS); ax.set_ylabel("RMB per MWh generated, ex-VAT"); ax.set_ylim(150, 520); est_shade(ax); ax.legend(loc="lower left", ncol=2)
finish(fig, ax, "chart_06_realised_price.png", "Segment revenue / generation from company filings; our estimates.", "Realised revenue per MWh")
index.append(("chart_06_realised_price.png", "Realised revenue per MWh"))

# 07 EPS long run
eps_hist = [0.8932, 0.5862, 0.7464, 0.7642, 0.5548]
eps_f = g("IS", "eps")[3:]
yrs = ["2021A", "2022A"] + YRS
vals = eps_hist + eps_f
fig, ax = plt.subplots(figsize=(7, 3.2))
cols = [C1] * 5 + [C2] * 5
ax.bar(range(10), vals, color=cols, width=0.62, edgecolor="white")
for i, v in enumerate(vals): ax.text(i, v + 0.015, f"{v:.2f}", ha="center", fontsize=7.5)
ax.set_xticks(range(10), yrs); ax.set_ylabel("RMB"); ax.set_ylim(0, 1.0)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=C1, label="Reported"), Patch(color=C2, label="Our estimate (base)")], loc="upper right", ncol=2)
finish(fig, ax, "chart_07_eps_history_forecast.png", "Company filings (2021-24 include coal; 2025 continuing only); our estimates.", "EPS: back to 2025 levels only by 2028E")
index.append(("chart_07_eps_history_forecast.png", "EPS history and forecast"))

# 08 interim profit
wq = wb["Interim"]; rq = R["q_npa"]
p25 = [wq[f"B{rq}"].value, wq[f"F{rq}"].value, wq[f"H{rq}"].value]; p26 = [wq[f"C{rq}"].value, wq[f"G{rq}"].value, wq[f"I{rq}"].value]
fig, ax = plt.subplots(figsize=(7, 3.2))
x = [0, 1, 2]
ax.bar([i - 0.17 for i in x], p25, width=0.32, color=C1, label="2025", edgecolor="white"); ax.bar([i + 0.17 for i in x], p26, width=0.32, color=C2, label="2026 (Q4 = our estimate)", edgecolor="white")
for i in x:
    ax.text(i - 0.17, max(p25[i], 0) + 60, f"{p25[i]:,.0f}", ha="center", fontsize=7.5); ax.text(i + 0.17, max(p26[i], 0) + 60, f"{p26[i]:,.0f}", ha="center", fontsize=7.5)
ax.axhline(0, color="#bfbfbf", lw=0.6)
ax.set_xticks(x, ["First half", "Third quarter", "Fourth quarter"]); ax.set_ylabel("RMB m"); ax.set_ylim(-300, 4000); ax.legend(loc="upper right")
finish(fig, ax, "chart_08_period_profit.png", "Company interim and 9M announcements (IFRS); Q4 2026E from our model.", "Attributable profit by period")
index.append(("chart_08_period_profit.png", "Attributable profit by period"))

# 09 margins
em = g("IS", "ebitda_m"); bm = g("IS", "ebit_m")
fig, ax = plt.subplots(figsize=(7, 3.2))
ax.plot(idx, [v * 100 for v in em], color=C1, lw=2, marker="o", ms=4, label="EBITDA margin"); ax.plot(idx, [v * 100 for v in bm], color=C2, lw=2, marker="o", ms=4, label="EBIT margin")
for i in (0, 2, 3, 7):
    ax.text(i, em[i] * 100 + 1.5, f"{em[i]:.0%}", ha="center", fontsize=7.5); ax.text(i, bm[i] * 100 - 4, f"{bm[i]:.0%}", ha="center", fontsize=7.5)
ax.set_xticks(idx, YRS); ax.set_ylabel("% of revenue"); ax.set_ylim(0, 100); est_shade(ax); ax.legend(loc="lower left", ncol=2)
finish(fig, ax, "chart_09_margins.png", "Company filings; our estimates. EBITDA adds back non-current impairment.", "Margins")
index.append(("chart_09_margins.png", "EBITDA and EBIT margins"))

# 10 CFO capex FCF
cfo = [v / 1000 for v in g("CF", "cfo")]; cap = [-v / 1000 for v in g("CF", "cf_capex")]; fcf = [v / 1000 for v in g("CF", "fcf")]
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.bar([i - 0.27 for i in idx], cfo, width=0.26, color=C1, label="Operating cash flow", edgecolor="white")
ax.bar(idx, cap, width=0.26, color=C2, label="Capex", edgecolor="white")
ax.bar([i + 0.27 for i in idx], fcf, width=0.26, color=C3, label="Free cash flow", edgecolor="white")
for i in idx: ax.text(i + 0.27, fcf[i] + (0.6 if fcf[i] >= 0 else -2.0), f"{fcf[i]:.1f}", ha="center", fontsize=7)
ax.axhline(0, color="#bfbfbf", lw=0.6); ax.set_xticks(idx, YRS); ax.set_ylabel("RMB bn"); ax.set_ylim(-12, 32); est_shade(ax); ax.legend(loc="lower right", ncol=3)
finish(fig, ax, "chart_10_cash_flow.png", "Company filings (reported CFO excludes interest paid of RMB3.3-3.6bn p.a.); our estimates (after interest).", "Cash flow: capex cuts turn free cash flow positive")
index.append(("chart_10_cash_flow.png", "Operating cash flow, capex, FCF"))

# 11 leverage
nde = g("BS", "nd_ebitda")
fig, ax = plt.subplots(figsize=(7, 3.2))
ax.plot(idx, nde, color=C1, lw=2, marker="o", ms=4)
for i, v in enumerate(nde): ax.text(i, v + 0.12, f"{v:.1f}x", ha="center", fontsize=7.5)
ax.set_xticks(idx, YRS); ax.set_ylabel("Net debt / EBITDA (x)"); ax.set_ylim(0, 8); est_shade(ax)
finish(fig, ax, "chart_11_leverage.png", "Company filings; our estimates. Net debt includes lease liabilities.", "Net debt / EBITDA peaks in 2026E")
index.append(("chart_11_leverage.png", "Net debt / EBITDA"))

# 12 receivables vs revenue
rec = [v / 1000 for v in g("BS", "rec")]; rev = [v / 1000 for v in g("IS", "rev")]
fig, ax = plt.subplots(figsize=(7, 3.2))
ax.bar([i - 0.17 for i in idx], rec, width=0.32, color=C1, label="Trade receivables (mostly subsidy arrears)", edgecolor="white")
ax.bar([i + 0.17 for i in idx], rev, width=0.32, color=GREY, label="Revenue", edgecolor="white")
for i in idx: ax.text(i - 0.17, rec[i] + 0.8, f"{rec[i]:.0f}", ha="center", fontsize=7)
ax.set_xticks(idx, YRS); ax.set_ylabel("RMB bn"); ax.set_ylim(0, 60); est_shade(ax); ax.legend(loc="upper left", ncol=2)
finish(fig, ax, "chart_12_receivables.png", "Company filings (1H26 receivables RMB46.9bn); our estimates (base case).", "Receivables now exceed a year of revenue")
index.append(("chart_12_receivables.png", "Trade receivables vs revenue"))

# 13 DPS
dps_hist = [0.1171, 0.2225, 0.2278, 0.1625]; dps_f = g("IS", "dps")[3:]
yrs2 = ["2022A", "2023A", "2024A", "2025A", "2026E", "2027E", "2028E", "2029E", "2030E"]
dv = dps_hist + dps_f
fig, ax = plt.subplots(figsize=(7, 3.2))
ax.bar(range(9), dv, color=[C1] * 4 + [C2] * 5, width=0.62, edgecolor="white")
for i, v in enumerate(dv): ax.text(i, v + 0.004, f"{v:.3f}", ha="center", fontsize=7.5)
ax.set_xticks(range(9), yrs2); ax.set_ylabel("RMB per share"); ax.set_ylim(0, 0.3)
ax.legend(handles=[Patch(color=C1, label="Declared"), Patch(color=C2, label="Our estimate (30% payout floor)")], loc="upper right", ncol=2)
finish(fig, ax, "chart_13_dps.png", "Company filings; our estimates. Payout is 30% of PRC GAAP profit under the 2025-27 plan.", "Dividend per share")
index.append(("chart_13_dps.png", "Dividend per share"))

# 14 peer scatter yield vs growth
fig, ax = plt.subplots(figsize=(7, 4.2))
groups = {"Subject": C2, "China renewables": C1, "Diversified IPPs": C1, "Defensive yield": C3}
lbl_off = {"916 HK": (6, -10), "1798 HK": (6, 2), "579 HK": (-30, 6), "3868 HK": (6, -10), "182 HK": (6, -2), "2380 HK": (6, -4), "836 HK": (6, 2), "902 HK": (-20, 8),
           "1071 HK": (-48, 6), "600905 CH": (6, 2), "600900 CH": (6, -3), "1816 HK": (6, -8), "2 HK": (6, 4), "3 HK": (6, -3)}
for p in peers:
    if p['tic'] == "001289 CH" or p['h1g'] is None: continue
    ax.scatter(p['yld'] / 100 * 100, p['h1g'], s=46, color=groups[p['grp']], edgecolor="white", linewidth=1.5, zorder=3)
    dx, dy = lbl_off.get(p['tic'], (6, 2))
    short = {"916 HK": "Longyuan", "1798 HK": "Datang Ren.", "579 HK": "Jingneng", "3868 HK": "Xinyi Energy", "182 HK": "Concord", "2380 HK": "China Power",
             "836 HK": "CR Power", "902 HK": "Huaneng", "1071 HK": "Huadian", "600905 CH": "3 Gorges Ren.", "600900 CH": "Yangtze", "1816 HK": "CGN Power", "2 HK": "CLP", "3 HK": "HK & China Gas"}
    ax.annotate(short.get(p['tic'], p['tic']), (p['yld'], p['h1g']), xytext=(dx, dy), textcoords="offset points", fontsize=7.5, color=INK)
ax.axhline(0, color="#bfbfbf", lw=0.8); ax.axvline(3.0, color="#bfbfbf", lw=0.8, ls="--")
ax.text(3.15, -45, "Screen: yield >= 3%\nand EPS not falling\n(upper-right quadrant)", fontsize=7.5, color=INK2)
ax.set_xlabel("Gross dividend yield on FY25 DPS (%)"); ax.set_ylabel("1H26 EPS change y/y (%)"); ax.set_xlim(0, 15); ax.set_ylim(-75, 30)
ax.legend(handles=[Patch(color=C2, label="Longyuan (H)"), Patch(color=C1, label="China renewables & IPPs"), Patch(color=C3, label="Defensive yield")], loc="lower right")
finish(fig, ax, "chart_14_peer_yield_vs_growth.png", "IBKR 26-Nov-2026; FY25/1H26 filings. 579 yield incl. special dividend; CNNP, Power Assets omitted (1H26 n.a.).", "Peers: yield vs earnings momentum")
index.append(("chart_14_peer_yield_vs_growth.png", "Peer dividend yield vs 1H26 EPS growth"))

# 15 peer P/B
pb = sorted([(p['tic'], p['pb']) for p in peers if p['pb'] and p['tic'] != "001289 CH"], key=lambda t: t[1])
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.barh(range(len(pb)), [v for _, v in pb], color=[C2 if t == "916 HK" else C1 for t, _ in pb], height=0.6, edgecolor="white")
for i, (t, v) in enumerate(pb): ax.text(v + 0.02, i, f"{v:.2f}x", va="center", fontsize=7.5)
ax.set_yticks(range(len(pb)), [t for t, _ in pb]); ax.set_xlabel("Price / latest book value per share (x)"); ax.set_xlim(0, 2.6)
ax.grid(axis="x", color=GRID, linewidth=0.6)
finish(fig, ax, "chart_15_peer_pb.png", "IBKR prices 26-Nov-2026; 1H26 book value ex-perpetuals from interim filings. A-share-only peers omitted.", "Price to book: Longyuan (orange) sits mid-pack")
index.append(("chart_15_peer_pb.png", "Peer price to book"))

# 16 52-week return
open52 = {"916 HK": 6.90, "001289 CH": 16.104, "1798 HK": 2.26, "600905 CH": 4.19, "579 HK": 2.38, "3868 HK": 1.14722, "182 HK": 0.32, "2380 HK": 3.41, "836 HK": 17.7768,
          "902 HK": 6.22, "1071 HK": 4.42, "600900 CH": 27.9665, "1816 HK": 2.99, "601985 CH": 8.54492, "2 HK": 65.8336, "6 HK": 50.2734, "3 HK": 7.00968}
ret = sorted([(p['tic'], p['px'] / open52[p['tic']] - 1) for p in peers], key=lambda t: t[1])
fig, ax = plt.subplots(figsize=(7, 3.8))
ax.barh(range(len(ret)), [v * 100 for _, v in ret], color=[C2 if t in ("916 HK", "001289 CH") else (C3 if t in ("600900 CH", "1816 HK", "601985 CH", "2 HK", "6 HK", "3 HK") else C1) for t, _ in ret], height=0.6, edgecolor="white")
for i, (t, v) in enumerate(ret): ax.text(v * 100 + (1 if v >= 0 else -1), i, f"{v:+.0%}", va="center", ha="left" if v >= 0 else "right", fontsize=7.5)
ax.axvline(0, color="#bfbfbf", lw=0.8)
ax.set_yticks(range(len(ret)), [t for t, _ in ret]); ax.set_xlabel("Price change, 52 weeks to 26-Nov-2026 (%)"); ax.set_xlim(-80, 45)
ax.grid(axis="x", color=GRID, linewidth=0.6)
ax.legend(handles=[Patch(color=C2, label="Longyuan"), Patch(color=C1, label="China renewables & IPPs"), Patch(color=C3, label="Defensive yield")], loc="lower right")
finish(fig, ax, "chart_16_peer_52w_return.png", "IBKR (last vs open 52 weeks earlier, excludes dividends; HK & China Gas uses its 26-Nov close and a base two days later).", "One-year price performance")
index.append(("chart_16_peer_52w_return.png", "Peer 52-week price change"))

# 17 scenario EPS
lab3 = ["2026E", "2027E", "2028E"]
sc = {k: [snap[k]["Attributable profit 2026E"], snap[k]["Attributable profit 2027E"], snap[k]["Attributable profit 2028E"]] for k in "123"}
fig, ax = plt.subplots(figsize=(7, 3.2))
for j, (k, nm, col) in enumerate([("3", "Bear", C2), ("1", "Base", C1), ("2", "Bull", C3)]):
    xs = [i + (j - 1) * 0.26 for i in range(3)]
    ax.bar(xs, [v / 1000 for v in sc[k]], width=0.24, color=col, label=nm, edgecolor="white")
    for xx, v in zip(xs, sc[k]): ax.text(xx, v / 1000 + 0.1, f"{v/1000:.1f}", ha="center", fontsize=7.5)
ax.axhline(4.638, color=GREY, lw=0.8, ls="--"); ax.text(2.45, 4.75, "FY25A 4.6", fontsize=7.5, color=INK2, ha="right")
ax.set_xticks(range(3), lab3); ax.set_ylabel("Attributable profit, RMB bn"); ax.set_ylim(0, 8); ax.legend(loc="upper left", ncol=3)
finish(fig, ax, "chart_17_scenarios.png", "Our estimates (Scenarios tab of the model).", "Scenario earnings")
index.append(("chart_17_scenarios.png", "Bull / base / bear attributable profit"))

# 18 DCF heatmap (diverging around current price)
wsn = wb["Sensitivity"]
gs = [wsn.cell(row=4, column=c).value for c in range(3, 8)]; ws_ = [wsn.cell(row=r, column=2).value for r in range(5, 10)]
mat = [[wsn.cell(row=r, column=c).value for c in range(3, 8)] for r in range(5, 10)]
px = wb["Inputs"][f"C{R['px_h']}"].value
div = LinearSegmentedColormap.from_list("div", ["#ec4647", "#efefef", "#257de0"])
def heat(mat, rows, cols, rlab, clab, name, title, src, rowfmt, colfmt, base=(2, 2)):
    fig, ax = plt.subplots(figsize=(7, 3.4))
    lo = min(min(r) for r in mat); hi = max(max(r) for r in mat)
    norm = TwoSlopeNorm(vcenter=px, vmin=min(lo, px - 0.01), vmax=max(hi, px + 0.01))
    ax.imshow(mat, cmap=div, norm=norm, aspect="auto")
    for i in range(len(rows)):
        for j in range(len(cols)):
            v = mat[i][j]; bold = (i, j) == base
            ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=8.5, color=INK, fontweight="bold" if bold else "normal")
    ax.set_xticks(range(len(cols)), [colfmt(c) for c in cols]); ax.set_yticks(range(len(rows)), [rowfmt(r) for r in rows])
    ax.set_xlabel(clab); ax.set_ylabel(rlab)
    ax.spines[:].set_visible(False); ax.set_title(title, loc="left", pad=10)
    fig.text(0.01, 0.01, "Source: " + src, fontsize=7, color=INK2)
    fig.tight_layout(rect=(0, 0.04, 1, 1)); fig.savefig(os.path.join(OUT, name), dpi=250); plt.close(fig)
heat(mat, ws_, gs, "WACC", "Terminal growth", "chart_18_dcf_sensitivity.png", f"DCF value per H share (HK$); blue above, red below the HK${px:.2f} price",
     "Our estimates (Sensitivity tab). Bold = base case (WACC 6.18%, growth 1.0%). Reference only; not used in the target.", lambda v: f"{v:.2%}", lambda v: f"{v:.1%}", base=(3, 2))
index.append(("chart_18_dcf_sensitivity.png", "DCF sensitivity (WACC x terminal growth)"))
coes = [wsn.cell(row=r, column=2).value for r in range(14, 19)]; roes = [wsn.cell(row=13, column=c).value for c in range(3, 8)]
mat2 = [[wsn.cell(row=r, column=c).value for c in range(3, 8)] for r in range(14, 19)]
heat(mat2, coes, roes, "Cost of equity", "Sustainable ROE", "chart_19_pb_roe_sensitivity.png", "P/B-ROE value per H share (HK$)",
     "Our estimates (Sensitivity tab). Centre = base case.", lambda v: f"{v:.1%}", lambda v: f"{v:.1%}")
index.append(("chart_19_pb_roe_sensitivity.png", "P/B-ROE sensitivity (COE x ROE)"))

# 20 football field
wv = wb["Valuation"]
ff = [("P/B-ROE (COE +/-1pp)", "ff_pb"), ("Peer P/B (25th-75th pct)", "ff_ppb"), ("Peer P/E (25th-75th pct)", "ff_ppe"),
      ("DCF, reference (WACC 5.2-6.7%)", "ff_dcf"), ("Yield-implied, reference (4-6%)", "ff_yld"), ("52-week range", "ff_52w")]
fig, ax = plt.subplots(figsize=(7, 3.8))
for i, (lab, k) in enumerate(reversed(ff)):
    lo, base, hi = [wv[f"{c}{R[k]}"].value for c in "BCD"]
    lo, hi = min(lo, hi), max(lo, hi)
    col = C1 if k in ("ff_pb", "ff_ppb", "ff_ppe") else GREY
    ax.barh(i, hi - lo, left=lo, height=0.5, color=col, edgecolor="white")
    ax.plot([base, base], [i - 0.25, i + 0.25], color=INK, lw=1.5)
    ax.text(lo - 0.12, i, f"{lo:.2f}", ha="right", va="center", fontsize=7.5); ax.text(hi + 0.12, i, f"{hi:.2f}", ha="left", va="center", fontsize=7.5)
ax.axvline(0, color="#bfbfbf", lw=0.8)
ax.axvline(px, color=C2, lw=1.2, ls="--"); ax.text(px - 0.1, len(ff) - 0.35, f"Price {px:.2f}", color=INK, fontsize=7.5, ha="right")
ax.axvline(pt, color=C3, lw=1.2); ax.text(pt + 0.1, len(ff) - 0.35, f"Target {pt:.2f}", color=INK, fontsize=7.5, ha="left")
ax.set_yticks(range(len(ff)), [l for l, _ in reversed(ff)]); ax.set_xlabel("HK$ per H share"); ax.set_xlim(-6.5, 11); ax.set_ylim(-1, len(ff))
ax.grid(axis="x", color=GRID, linewidth=0.6)
ax.legend(handles=[Patch(color=C1, label="Weighted in target"), Patch(color=GREY, label="Reference only")], loc="lower left", fontsize=7.5)
finish(fig, ax, "chart_20_football_field.png", "Our estimates; IBKR. Black tick = base value. Target weights: P/B-ROE 60%, peer P/B 20%, peer P/E 20%.", "Valuation summary")
index.append(("chart_20_football_field.png", "Valuation football field"))


# 21 ours vs consensus EPS
from consensus_data import CONS
ceps = CONS["eps"][2]; cn = CONS["n"][2]
oeps = g("IS", "eps")[3:]
lab5 = [f"{y}\n(n={n})" for y, n in zip(YRS[3:], cn)]
fig, ax = plt.subplots(figsize=(7, 3.3))
x5 = list(range(5))
ax.bar([i - 0.18 for i in x5], oeps, width=0.34, color=C1, label="Our estimate (base)", edgecolor="white")
ax.bar([i + 0.18 for i in x5], ceps, width=0.34, color=C2, label="Consensus mean", edgecolor="white")
for i in x5:
    ax.text(i - 0.18, oeps[i] + 0.012, f"{oeps[i]:.2f}", ha="center", fontsize=7.5)
    ax.text(i + 0.18, ceps[i] + 0.012, f"{ceps[i]:.2f}", ha="center", fontsize=7.5)
    ax.text(i, -0.075, f"{oeps[i]/ceps[i]-1:+.0%}", ha="center", fontsize=7.5, color=INK2)
ax.axhline(0, color="#bfbfbf", lw=0.6)
ax.set_xticks(x5, lab5); ax.set_ylabel("EPS, RMB"); ax.set_ylim(-0.1, 1.0); ax.legend(loc="upper left", ncol=2)
ax.text(4.45, -0.075, "ours vs cons.", ha="left", fontsize=7, color=INK2)
finish(fig, ax, "chart_21_vs_consensus.png", "Our estimates; consensus from a LinqAlpha export supplied by the reader (26-Nov-2026); n = number of EPS estimates.", "EPS: our base case vs consensus")
index.append(("chart_21_vs_consensus.png", "EPS vs consensus"))


# 22 coal segment share of group revenue vs operating profit
wce = wb["Coal exit"]
yrs7 = ["2018", "2019", "2020", "2021", "2022", "2023"]
rs = [wce[f"{c}{R['cs_revsh']}"].value * 100 for c in "CDEFGH"]
ps = [wce[f"{c}{R['cs_opsh']}"].value * 100 for c in "CDEFGH"]
fig, ax = plt.subplots(figsize=(7, 3.2))
x6 = list(range(6))
ax.bar([i - 0.18 for i in x6], rs, width=0.34, color=C1, label="Share of group revenue", edgecolor="white")
ax.bar([i + 0.18 for i in x6], ps, width=0.34, color=C2, label="Share of group operating profit", edgecolor="white")
for i in x6:
    ax.text(i - 0.18, rs[i] + 0.8, f"{rs[i]:.0f}%", ha="center", fontsize=7.5); ax.text(i + 0.18, ps[i] + 0.8, f"{ps[i]:.1f}%", ha="center", fontsize=7.5)
ax.set_xticks(x6, yrs7); ax.set_ylabel("% of group"); ax.set_ylim(0, 42); ax.legend(loc="upper right", ncol=1)
finish(fig, ax, "chart_22_coal_contribution.png", "Company results announcements 2019-2024 (segment data; group figures as first reported). Coal revenue includes coal trading.", "Coal segment: a quarter of revenue, a twentieth of profit")
index.append(("chart_22_coal_contribution.png", "Coal segment share of group revenue and operating profit"))

with open(os.path.join(OUT, "chart_index.txt"), "w") as f:
    for n, d in index: f.write(f"{n}\t{d}\n")
print("charts:", len(index))

"""Report content for the Longyuan initiation. Numbers come from M.json (the recalculated model)."""
import json
M = json.load(open("M.json"))
Y = M["years"]
FX = M["I.fx"]; PX = M["I.px_h"]


def f0(x): return f"{x:,.0f}"
def f1(x): return f"{x:,.1f}"
def f2(x): return f"{x:,.2f}"
def f3(x): return f"{x:,.3f}"
def pc(x, d=1): return f"{x*100:.{d}f}%"
def pcs(x, d=1): return f"{x*100:+.{d}f}%"
def bn(x, d=1): return f"RMB{x/1000:,.{d}f}bn"
def xx(x, d=1): return f"{x:.{d}f}x"
def ix(y): return Y.index(y)
def g(k, y): return M[k][ix(y)]


B = []  # blocks
def H1(t): B.append({"t": "h1", "text": t})
def H2(t): B.append({"t": "h2", "text": t})
def P(t, style=None): B.append({"t": "p", "text": t, "style": style})
def BUL(items): B.append({"t": "bullets", "items": items})
def CH(file, cap): B.append({"t": "chart", "file": file, "caption": cap})
def PB(): B.append({"t": "pb"})
def TB(title, head, rows, widths, source, align=None, bold_rows=(), font=8):
    B.append({"t": "table", "title": title, "head": head, "rows": rows, "widths": widths, "source": source,
              "align": align or (["l"] + ["r"] * (len(head) - 1)), "bold_rows": list(bold_rows), "font": font})

# ---------- derived figures ----------
pt = M["V.pt"]; up = M["V.pt_up"]; tsr = M["V.pt_tsr"]; rating = M["V.rating"]
mcap_h = PX * M["I.sh_tot"] / 1000
ah = M["I.px_a"] / (PX * FX) - 1
px_rmb = PX * FX
pb26 = px_rmb / g("IS.bvps", "2026E")
pe26 = px_rmb / g("IS.eps", "2026E"); pe27 = px_rmb / g("IS.eps", "2027E"); pe25 = px_rmb / g("IS.eps", "2025A")
y26 = g("IS.dps", "2026E") / FX / PX; y27 = g("IS.dps", "2027E") / FX / PX; y25 = g("IS.dps", "2025A") / FX / PX
coe = M["I.coe"]; gpb = M["I.g_pb"]
implied_roe = gpb + pb26 * (coe - gpb)
buy_below = (pt + g("IS.dps", "2026E") / FX) / 1.15
S = M["SNAP"]
CN = {k[5:]: v for k, v in M.items() if k.startswith("CONS.")}
comps = {r[1]: r for r in M["COMPS"]}
def cp(tic, col):  # comps column index helper (0-based columns of the Comps sheet)
    return comps[tic][col]
CIDX = dict(name=0, tic=1, grp=2, px=3, eps25=7, h1g=19, pe25=15, peltm=16, yld=17, pay=18, pb=20, gear=12)
def cv(tic, k): return comps[tic][CIDX[k]]
q = {k: M[f"Q.{k}"] for k in ["q_rev", "q_npa", "q_ebit", "q_oi"]}
# Q columns: 1H25,1H26,9M25,9M26,3Q25,3Q26,Q4 25,Q4 26E

# =====================================================================
# FRONT PAGE
# =====================================================================
B.append({"t": "title", "text": "China Longyuan Power Group (916 HK / 001289 CH)",
          "sub": f"Initiating coverage: {rating}, 12-month target HK${pt:.2f}. The wind leader is near an earnings trough and priced for a slow recovery. At a 30% payout it yields too little for an income portfolio.",
          "date": "Equity research | China utilities and renewables | 26 November 2026"})
TB("Market data", ["Item", "Value", "Item", "Value"], [
    ["Rating (Buy / Hold / Sell)", rating, "H-share price (26-Nov-2026, intraday)", f"HK${PX:.3f}"],
    ["12-month price target", f"HK${pt:.2f}", "A-share price (001289 CH)", f"RMB{M['I.px_a']:.2f}"],
    ["Upside to target", pcs(up), "A-share premium to H", pc(ah, 0)],
    ["Expected total return incl. FY26E dividend", pcs(tsr), "52-week range (H)", "HK$4.905 to 8.57"],
    ["Market cap at H price (all shares)", f"HK${mcap_h:,.1f}bn", "Shares in issue (A + H)", f"{M['I.sh_tot']:,.0f}m ({M['I.sh_a']:,.0f}m A, {M['I.sh_h']:,.0f}m H)"],
    ["FY26E P/E | P/B", f"{xx(pe26)} | {xx(pb26, 2)}", "Controlling shareholder", "CHN Energy, ~58.7%"],
    ["FY26E gross / net dividend yield", f"{pc(y26)} / {pc(y26*(1-M['I.wht']))}", "Net debt / EBITDA, FY26E", xx(g('BS.nd_ebitda', '2026E'))],
    ["Consensus EPS FY26E | FY27E (14 analysts)", f"RMB{CN['eps'][0]:.3f} | {CN['eps'][1]:.3f}", "Our EPS vs consensus, FY26E | FY27E", f"{pcs(CN['x_eps'][0],0)} | {pcs(CN['x_eps'][1],0)}"],
], [30, 18, 30, 22], "IBKR market data (26-Nov-2026); ECB FX (25-Nov-2026, HK$1 = RMB0.85171); company filings; our estimates. Net yield assumes 10% PRC withholding.", align=["l", "r", "l", "r"])

P(f"We initiate on China Longyuan Power with a Hold rating and a 12-month price target of HK${pt:.2f}. That is {pc(up)} above the HK${PX:.3f} H-share price on the morning of 26 November 2026, and about {pc(tsr, 0)} including our FY26E dividend. We use a Buy / Hold / Sell scale: Buy above a 15% expected total return, Sell below minus 10%, Hold in between.", "lead")
P(f"You asked whether Longyuan fits a search for defensive businesses with a moderate to high dividend yield and some growth. On the evidence in hand it does not. Our FY26E gross yield on the H shares is {pc(y26)} ({pc(y26*(1-M['I.wht']))} after the 10% withholding tax most H-share holders pay). Attributable profit is falling for a second year: minus 27% in FY25, minus {pc(-g('IS.npa_g','2026E'),0)} in our FY26E. Net debt is {xx(g('BS.nd_ebitda','2026E'))} EBITDA. The dividend policy is a 30% payout floor on PRC GAAP profit (of the HK-listed power companies we compare, only Concord paid out less of FY25 earnings), and profit swings with wind speeds, curtailment and market-set tariffs, which makes the earnings cyclical.")
P(f"The rating is Hold because the price already reflects most of this. At {xx(pb26, 2)} FY26E book value and our {pc(coe)} cost of equity, the H shares discount a sustainable ROE of about {pc(implied_roe)}. Our base case gets to {pc(M['V.v_roes'])} on average across 2027-28E as wind hours normalise and capex falls. Capex was cut 53% in 1H26, which turns free cash flow positive in FY26E (after interest, before dividends). It was negative in each of 2023, 2024 and 2025. October generation rose 22.6% y/y, after a 0.5% decline over the first nine months. The A-share placement of up to RMB5bn reads like dilution, but it would be priced off an A share that trades at {pc(ah,0)} above the H share, and it adds about 1% to book value per share in our model.")
P(f"Our numbers are well below the street. The consensus you supplied (a LinqAlpha export pulled on 26 November, 14 EPS estimates) has FY26 EPS of RMB{CN['eps'][0]:.3f} and FY27 of RMB{CN['eps'][1]:.3f}; ours are {pc(-CN['x_eps'][0],0)} and {pc(-CN['x_eps'][1],0)} lower, and our dividends are {pc(-CN['x_dps'][0],0)} to {pc(-CN['x_dps'][1],0)} lower. On consensus the H shares trade at {xx(CN['ntm_cpe'])} NTM earnings with a {pc(CN['ntm_cyld'])} NTM yield, comfortably above the 3% yield hurdle in our screen. We do not think those estimates will hold. Consensus FY26 revenue needs a fourth quarter about 70% above last year's, and consensus profit needs RMB1.1-1.3bn in a quarter that lost money in 2025. We expect estimates to fall toward ours by the FY26 results in late March 2027, and that revision is the main reason not to buy before then.")
P(f"Of the 16 listed peers we screened, four fit the brief better: Hong Kong and China Gas (3 HK, {pc(cv('3 HK','yld'))} yield, 1H26 EPS {pcs(cv('3 HK','h1g'),0)}, though its FY25 dividend exceeded earnings), CLP Holdings (2 HK, {pc(cv('2 HK','yld'))}, {pcs(cv('2 HK','h1g'),0)}), China Yangtze Power (600900 CH through Stock Connect, {pc(cv('600900 CH','yld'))}, {pcs(cv('600900 CH','h1g'),0)}) and CGN Power (1816 HK, {pc(cv('1816 HK','yld'))}, {pcs(cv('1816 HK','h1g'),0)}). Power Assets (6 HK, {pc(cv('6 HK','yld'))}, net cash) fits on yield and balance sheet; disposal gains distort its 1H26 earnings. The high-yield China power producers pay more (Huaneng {pc(cv('902 HK','yld'))}, China Power {pc(cv('2380 HK','yld'))}, Huadian {pc(cv('1071 HK','yld'))}), but their 1H26 EPS fell 24% to 52%. We would look at Longyuan again below about HK${buy_below:.2f}, where our rating rule turns Buy, or once wind realised prices stop falling.")
P("Readiness: review-ready. Reported figures come from company filings on HKEXnews. Prices are IBKR quotes from the 26 November 2026 session, and FX is the ECB reference rate for 25 November. Consensus for Longyuan comes from the LinqAlpha export you supplied (pulled 26 November; 14 EPS estimates for FY26 and FY27). It does not date the individual estimates, so we cannot tell how many predate the 29 October nine-month results. Peers have no consensus in this report, and figures for the three A-share-only peers come from secondary summaries of their filings.", "note")

hdr = ["RMB m, Dec YE", "2024A", "2025A", "2026E", "2027E", "2028E"]
yy = ["2024A", "2025A", "2026E", "2027E", "2028E"]
TB("Forecasts and valuation (H-share price)", hdr, [
    ["Revenue"] + [f0(g("IS.rev", y)) for y in yy],
    ["EBITDA"] + [f0(g("IS.ebitda", y)) for y in yy],
    ["Attributable profit"] + [f0(g("IS.npa", y)) for y in yy],
    ["EPS (RMB)"] + [f3(g("IS.eps", y)) for y in yy],
    ["EPS growth"] + [pcs(g("IS.eps_g", y)) for y in yy],
    ["DPS (RMB)"] + [f3(g("IS.dps", y)) for y in yy],
    ["P/E (x)"] + [xx(px_rmb / g("IS.eps", y)) for y in yy],
    ["P/B (x)"] + [xx(px_rmb / g("IS.bvps", y), 2) for y in yy],
    ["Gross dividend yield"] + [pc(g("IS.dps", y) / FX / PX) for y in yy],
    ["ROE"] + [pc(g("IS.roe", y)) for y in yy],
    ["Net debt / EBITDA (x)"] + [xx(g("BS.nd_ebitda", y)) for y in yy],
    ["Consensus EPS (RMB)", "n/a", "n/a"] + [f3(v) for v in CN["eps"][:3]],
    ["Our EPS vs consensus", "n/a", "n/a"] + [pcs(v, 0) for v in CN["x_eps"][:3]],
], [28, 14, 14, 14, 14, 14], "Company filings (2024A restated for common-control acquisitions; continuing operations), our estimates; consensus from a LinqAlpha export supplied by the reader (26-Nov-2026). Multiples at HK$5.255.")
CH("chart_01_share_price.png", "Figure 1: The H shares are 72% below their December 2021 peak and close to the 52-week low")
PB()

# =====================================================================
# THESIS
# =====================================================================
H1("Investment thesis")
H2("Earnings are near the bottom, and the recovery will be slow")
P(f"Longyuan earned RMB3,007m attributable profit in the first nine months of 2026, down 35.8% y/y. The third quarter alone was RMB{q['q_npa'][5]:,.0f}m against RMB{q['q_npa'][4]:,.0f}m a year earlier. Three things drove the fall. Wind utilisation dropped 132 hours (to 1,379) on weaker wind and more curtailment. The average wind tariff fell RMB20/MWh y/y in 1H26 (to RMB457 including VAT) as more output was sold at market prices. Other net income halved after a change to the VAT refund scheme. Depreciation kept rising with the fleet, up 9.3% in 1H26.")
P(f"We forecast FY26E attributable profit of {bn(g('IS.npa','2026E'),2)}, minus {pc(-g('IS.npa_g','2026E'),0)}. That needs a fourth quarter of about RMB{q['q_npa'][7]:,.0f}m, compared with a RMB42m loss in Q4 2025. October generation rose 22.6% y/y (wind up 15.2%, solar up 57.2% helped by the 1,090 MW Cangzhou solar acquisition), so the volume side supports it. Q4 is always the weak quarter, because year-end impairments, bonuses and tax true-ups land there. For 2027E we model {bn(g('IS.npa','2027E'),2)} (plus {pc(g('IS.npa_g','2027E'),0)}), assuming wind hours recover to 1,960 on our model basis (about 2,000 on the company's reported basis) and wind revenue per MWh falls another 3%. EPS gets back to the FY25 level only in 2028E.")
H2("Lower capex changes the cash story first")
P(f"Capex fell to RMB5.6bn in 1H26 from RMB11.8bn a year earlier, and 2026 additions are running well behind the 4.5 GW plan in the FY25 annual report (2.05 GW in nine months, over half of it the Cangzhou acquisition). We model RMB15bn of capex in FY26E and RMB18bn a year after that, against RMB21-29bn in 2023-25. On that basis free cash flow after interest turns positive in FY26E ({bn(g('CF.fcf','2026E'))}) and reaches {bn(g('CF.fcf','2028E'))} by 2028E. Net debt to EBITDA peaks at {xx(g('BS.nd_ebitda','2026E'))} this year and falls to {xx(g('BS.nd_ebitda','2028E'))} by 2028E. Leverage stays high, but it is now falling. In our base case free cash flow covers the dividend in 2026E and again from 2028E; 2027E is a gap year because the FY26 dividend is paid while capex steps back up to RMB18bn.")
H2("Document 136 turned a tariff utility into a merchant generator")
P("Before June 2025 most of Longyuan's output was sold at fixed benchmark tariffs, with a central-government subsidy on top for older projects. Document No. 136, issued by the NDRC and NEA in January 2025, sends all new-energy output into the power market. Existing projects keep a mechanism price capped at the local coal benchmark for a guaranteed volume. New projects bid for their mechanism price and volume, with the gap to market prices settled like a contract for difference. By March 2026, 30 provinces had issued implementation rules and 29 had run auctions, according to the company. The result is lower and more variable tariffs on new capacity. Longyuan's wind tariff fell from RMB527/MWh (including VAT) in 2024 to 475 in 2025 and 457 in 1H26. We think this caps the multiple the market will pay for growth: each new gigawatt now earns whatever its auction allows, where it used to earn a guaranteed tariff.")
H2("What the price already assumes")
P(f"At HK${PX:.3f} (RMB{px_rmb:.2f}) the H shares trade at {xx(pb26,2)} our end-2026E book value of RMB{g('IS.bvps','2026E'):.2f}. In a Gordon growth framework with an {pc(coe)} cost of equity and 2% long-run growth, that multiple implies a sustainable ROE of {pc(implied_roe)}. Our base case ROE is {pc(g('IS.roe','2026E'))} in 2026E, {pc(g('IS.roe','2027E'))} in 2027E and {pc(g('IS.roe','2028E'))} in 2028E. The market is pricing roughly the recovery we model. The share price fell 24% over the past 52 weeks while reported earnings fell about 28% to 36%, so the de-rating and the earnings decline have moved together. Forecasters have not caught up. Consensus FY26 net income of RMB{CN['ni'][0]/1000:.2f}bn (14 estimates) needs RMB1.1-1.3bn in the fourth quarter, and one broker's third-quarter forecast reported in the Chinese financial press (RMB0.83bn) was nearly double the actual A-share-basis figure of RMB0.44bn. On consensus EPS the H shares trade at {xx(px_rmb/CN['eps'][0])} FY26 and {xx(px_rmb/CN['eps'][1])} FY27 earnings; on ours, {xx(pe26)} and {xx(pe27)}. By our test the decline is not yet fully priced in, because the share price has moved and the estimates have not. The FY26 results in late March 2027 should force the revisions.")
H2("Where we differ from the obvious reading")
P(f"The A-share placement helps H-share holders. The CSRC approved the registration on 21 August 2026. The issue price must be at least 80% of the 20-day average A-share price, and the A share was RMB{M['I.px_a']:.2f} on 26 November. At our assumed RMB11.50, the company issues about 435m new shares, 5.2% of the share count, at 2.6 times the H-share price and above book value per share. Our end-2027E book value per share is about 1% higher with the placement than without it. EPS dilution is about 3% to 4% once the interest saved on RMB5bn of debt comes through.")
P("We are more cautious than a simple trough-and-recovery view on tariffs. Wind realised revenue per MWh fell 13% in 2025 and another 3% in the first nine months of 2026. Three forces keep pushing it down: more parity (unsubsidised) projects in the mix, market sales under Document 136, and subsidy roll-off on the oldest wind farms as they reach their lifetime subsidised hours. We cut realised wind revenue per MWh by 3.5% in 2026E, 3% in 2027E, 2% in 2028E and smaller amounts after that. If those cuts prove too deep, the bull case is the place to look.")
H2("The strongest argument against Hold")
P(f"The bull argument is that the earnings trough is a weather event. Wind speeds at Longyuan's sites fell 0.1 m/s in 2025 and 0.19 m/s in 1H26, so mean reversion alone would add back 100 to 150 hours. October's 22.6% generation increase suggests it may be starting. Trade receivables of RMB46.9bn, mostly unpaid renewable subsidies, are larger than the RMB{mcap_h*FX:,.1f}bn market value of the whole company at the H-share price, so any settlement programme would cut debt quickly. Our bull case (wind hours back to about 2,030, flat realised prices from 2028E, RMB3bn a year of subsidy collections, payout up to 40%) is worth HK${S['2']['Weighted value per H share']:.2f} per share.")
P("Our verdict on that argument is later. One strong month does not establish a new run-rate. The 1H26 interim says curtailment rose alongside the weaker wind, and curtailment does not mean-revert. The directors state that subsidy receivables have no due date, and we have no schedule for settlement. If November and December generation repeat October's pattern and the FY26 results show a profitable fourth quarter, the case for upgrading gets stronger.")
P(f"The bear argument is that profits can fall much further. Three Gorges Renewables' attributable profit fell 68% in 1H26 and Datang Renewable's EPS fell 65%. With net debt at {xx(g('BS.nd_ebitda','2026E'))} EBITDA, equity is a thin slice of enterprise value: in our bear case the DCF equity value is negative and the weighted value is HK${S['3']['Weighted value per H share']:.2f}. Our verdict there is weaker. State control and an A share trading at three times the H price give the company access to equity on terms its distressed peers do not have. Datang Renewable and Concord trade at 0.22-0.26x book, which would put Longyuan around HK$2.4-2.8. That is a more realistic floor marker than our bear-case Gordon value.")
PB()

# =====================================================================
# DEFENSIVE INCOME SCREEN
# =====================================================================
H1("For a defensive-income portfolio: how Longyuan compares")
P("We built the screen around the brief: a moderate to high dividend yield, earnings that are not falling, and some growth. We used two tests that can be checked from reported data: a gross yield on FY25 dividends of at least 3%, and 1H26 EPS at least flat y/y. Both thresholds are judgement and sit in the model so you can change them. The universe is 16 listed companies: China renewables, diversified China power producers (IPPs), and a defensive group of hydro, nuclear and Hong Kong utilities.")
scr = [t for t in ["3 HK", "2 HK", "6 HK", "600900 CH", "1816 HK", "601985 CH", "836 HK", "902 HK", "1071 HK", "2380 HK", "916 HK", "1798 HK", "579 HK", "3868 HK", "600905 CH", "182 HK"]]
def fmt_or(v, f):
    return f(v) if isinstance(v, (int, float)) else (v or "n.a.")
rows = []
for t in scr:
    r = comps[t]
    rows.append([r[0], t, fmt_or(r[17], pc), fmt_or(r[19], pcs), fmt_or(r[18], lambda v: pc(v, 0)), fmt_or(r[16], xx), fmt_or(r[20], lambda v: xx(v, 2)), r[23]])
TB("Defensive-income screen (prices 26-Nov-2026)", ["Company", "Ticker", "Yield FY25", "1H26 EPS y/y", "Payout FY25", "P/E LTM", "P/B", "Fits brief"], rows,
   [27, 11, 10, 11, 10, 10, 9, 10], "IBKR; company FY25 results and 1H26 interims (HKEXnews); A-share-only names from secondary summaries. Yields are gross, on FY25 DPS, in the trading currency. LTM = FY25 less 1H25 plus 1H26. Power Assets 1H26 EPS includes disposal gains; CNNP 1H26 not collected. Hong Kong and China Gas priced at the 26-Nov-2026 close.")
CH("chart_14_peer_yield_vs_growth.png", "Figure 2: The defensive names are still growing their earnings; the high-yield IPPs pay out of falling earnings")
P(f"Four names pass both tests: Hong Kong and China Gas (3 HK), CLP Holdings, China Yangtze Power and CGN Power. Hong Kong and China Gas (Towngas) passes most clearly: a {pc(cv('3 HK','yld'))} yield on its HK$0.35 FY25 dividend and 1H26 EPS up {pc(cv('3 HK','h1g'),0)}. Operating profit after tax rose 19% in 1H26 as its growth businesses, outside the Hong Kong and mainland gas utilities, tripled their operating profit. The FY25 dividend, though, was {pc(cv('3 HK','pay'),0)} of FY25 EPS, so holding it flat depends on earnings growth continuing, and at {xx(cv('3 HK','peltm'))} LTM earnings and {xx(cv('3 HK','pb'),2)} book it is the most expensive name in the group. Hong Kong gas volumes fell 3.5% in 1H26; the company raised its town gas tariff from 1 August 2026. Net gearing is 43%.")
P(f"CLP Holdings yields {pc(cv('2 HK','yld'))} on its HK$3.20 FY25 dividend, which it has raised from HK$3.15. Its 1H26 operating earnings before fair value movements rose 9.7%, and most of its profit comes from the regulated Hong Kong electricity business. China Yangtze Power paid RMB1.00 per share for FY25, a {pc(cv('600900 CH','pay'),0)} payout, and its 1H26 EPS rose 13% on good water flows at Three Gorges and lower finance costs. HK-based investors can buy it through Northbound Stock Connect, where a 10% dividend withholding applies. CGN Power yields {pc(cv('1816 HK','yld'))} with 1H26 EPS up 2.5%, but it carries more debt (net debt 175% of equity) than the other two.")
P(f"Power Assets yields {pc(cv('6 HK','yld'))} and now holds HK$42.5bn of net cash after selling its stakes in UK Power Networks and UK Rails. That makes it the safest balance sheet in the group. The open question is growth: the dividend payout on FY25 earnings was {pc(cv('6 HK','pay'),0)}, and future growth depends on how and when it reinvests the cash. China Resources Power is the closest call among the China names: a {pc(cv('836 HK','yld'))} yield, 1H26 EPS down 16%, and a 40% payout that leaves room to keep paying.")
P(f"The three big state IPPs look attractive on yield: Huaneng {pc(cv('902 HK','yld'))}, China Power {pc(cv('2380 HK','yld'))}, Huadian {pc(cv('1071 HK','yld'))}. Their 1H26 EPS fell 29%, 52% and 24%. China Power raised its payout to 70% and still declared no 2026 interim dividend. Jingneng's {pc(cv('579 HK','yld'))} includes a one-off special dividend. Those yields are calculated on last year's dividends, and this year's earnings are much lower.")
P(f"Longyuan sits in the middle on valuation and at the bottom on income. Its FY25 dividend of RMB0.1625 gives a {pc(cv('916 HK','yld'))} trailing yield. Our FY26E dividend of RMB{g('IS.dps','2026E'):.3f} (30% of PRC GAAP profit, spread over the post-placement share count) gives {pc(y26)} gross, and our NTM yield is {pc(CN['ntm_oyld'])}. On consensus dividends the NTM yield would be {pc(CN['ntm_cyld'])}, which is why Longyuan can look like a fit on a data screen. For a holder of H shares through a broker, the company withholds 10% at source, because shares registered to HKSCC Nominees are treated as held by a non-resident enterprise. Individual holders on the register pay 10% to 20% depending on their tax treaty.")
CH("chart_16_peer_52w_return.png", "Figure 3: The market has already moved money from renewables into regulated and hydro names")
PB()

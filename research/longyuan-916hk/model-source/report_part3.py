from report_part2 import *

PY = Y[3:]  # projection years

# =====================================================================
# FORECASTS
# =====================================================================
H1("Forecasts")
H2("How the model works")
P("The model builds revenue from capacity, hours and realised revenue per MWh for wind and solar separately. Costs follow simple drivers: depreciation as a rate on average net fixed assets, repairs per gigawatt, other operating costs as a share of revenue, and personnel and administration growing 3% a year after 2026. Finance cost is a rate on opening borrowings. Borrowings balance the sheet against a RMB2.5bn cash floor, so there is no circular reference. Every driver sits on the Inputs tab of the workbook, with a switch between base, bull and bear cases. The model reproduces reported 2023-25 operating profit, attributable profit, total assets and capacity to the nearest RMB1m (Checks tab).")
TB("Base-case assumptions", ["Driver", "2026E", "2027E", "2028E", "2029E", "2030E"], [
    ["Wind capacity added (MW)"] + [f0(v) for v in M["S.wind_add_base"]],
    ["Solar capacity added (MW)"] + [f0(v) for v in M["S.solar_add_base"]],
    ["Wind hours, model basis"] + [f0(v) for v in M["S.wind_hrs_base"]],
    ["Solar hours, model basis"] + [f0(v) for v in M["S.solar_hrs_base"]],
    ["Wind revenue per MWh, y/y"] + [pcs(v) for v in M["S.wind_px_g_base"]],
    ["Solar revenue per MWh, y/y"] + [pcs(v) for v in M["S.solar_px_g_base"]],
    ["Capex (RMB m)"] + [f0(v) for v in M["S.capex_base"]],
    ["Other net income (RMB m)"] + [f0(v) for v in M["S.oth_inc_base"]],
    ["Impairment of non-current assets (RMB m)"] + [f0(v) for v in M["S.imp_base"]],
    ["Change in receivables (RMB m)"] + [f0(v) for v in M["S.d_rec_base"]],
    ["D&A rate on average net fixed assets"] + [pc(v) for v in M["A.da_rate"]],
    ["Net finance cost / opening borrowings"] + [pc(v, 2) for v in M["A.fin_rate"]],
    ["Effective tax rate"] + [pc(v) for v in M["A.tax"]],
    ["Non-controlling interests, % of profit"] + [pc(v) for v in M["A.nci_pct"]],
    ["Payout, % of PRC GAAP profit"] + [pc(v, 0) for v in M["S.payout_base"]],
    ["Equity raised (RMB m)"] + [f0(v) for v in M["A.raise"]],
], [40, 12, 12, 12, 12, 12], "Our assumptions; history and rationale for each in the Inputs tab of the model.")
H2("Revenue")
P(f"Revenue falls slightly in FY26E to {bn(g('IS.rev','2026E'))} and then grows about 4.7% a year to {bn(g('IS.rev','2030E'))} in 2030E. The arithmetic for 2027E: average capacity is about 7.5% higher, wind hours recover 2%, and realised prices fall 3% for wind and 2% for solar. Wind generation reaches {f0(g('Operations.wgen','2027E'))} GWh and solar {f0(g('Operations.sgen','2027E'))} GWh. Solar rises to {pc(g('Operations.solar_mix','2030E'),0)} of generation by 2030E, and wind's share of revenue drops from 86% to 81%.")
CH("chart_03_revenue_by_segment.png", "Figure 14: Revenue growth resumes in 2027E, led by solar")
H2("Costs and margins")
P(f"Depreciation rises from RMB12.9bn in 2025 to {bn(g('IS.da','2026E'))} in FY26E and {bn(g('IS.da','2030E'))} in 2030E, more slowly than before because capex is lower. We model personnel costs of RMB3.95bn in FY26E, below FY25's RMB4.06bn, and repairs of about RMB23m per GW. Other operating costs stay at about 6% of revenue. EBITDA margin (with impairment added back) is {pc(g('IS.ebitda_m','2026E'))} in FY26E, against {pc(g('IS.ebitda_m','2025A'))} in 2025 and {pc(g('IS.ebitda_m','2023A'))} in 2023, and recovers slowly to {pc(g('IS.ebitda_m','2030E'))}. The EBIT margin falls to {pc(g('IS.ebit_m','2026E'))} in FY26E and climbs back to {pc(g('IS.ebit_m','2030E'))} by 2030E as revenue grows faster than depreciation.")
CH("chart_09_margins.png", "Figure 15: Margins bottom in 2026E")
H2("Profit, dividends and the balance sheet")
P(f"Attributable profit is {bn(g('IS.npa','2026E'),2)} in FY26E, {bn(g('IS.npa','2027E'),2)} in 2027E and {bn(g('IS.npa','2028E'),2)} in 2028E. EPS is RMB{g('IS.eps','2026E'):.3f}, {g('IS.eps','2027E'):.3f} and {g('IS.eps','2028E'):.3f}, after the placement adds about 435m shares in 2027E. At 30% of PRC GAAP profit, DPS is RMB{g('IS.dps','2026E'):.3f}, {g('IS.dps','2027E'):.3f} and {g('IS.dps','2028E'):.3f}. ROE moves from {pc(g('IS.roe','2026E'))} to {pc(g('IS.roe','2028E'))}. Borrowings fall from RMB151.5bn at end-2025 to {bn(g('BS.borr','2028E'))} at end-2028E, and net gearing (company definition) falls from 63% to {pc(g('BS.gear','2028E'),0)}.")
H2("Our estimates against consensus")
def trio(k_o, k_c, k_x, fmt):
    out = []
    for i, y in enumerate(["2026E", "2027E", "2028E"]):
        o = g(k_o, y) if k_o.startswith(("IS.", "BS.")) else M[k_o][i]
        out += [fmt(o), fmt(CN[k_c][i]), pcs(CN[k_x][i], 0)]
    return out
TB("Our base case vs consensus (RMB m unless stated)", ["", "26E ours", "26E cons.", "diff", "27E ours", "27E cons.", "diff", "28E ours", "28E cons.", "diff"], [
    ["Revenue"] + trio("IS.rev", "rev", "x_rev", f0), ["EBITDA"] + trio("IS.ebitda", "ebitda", "x_ebitda", f0), ["EBIT"] + trio("IS.ebit", "ebit", "x_ebit", f0),
    ["Net finance / interest"] + trio("IS.nfin", "int", "x_int", f0), ["Profit before tax"] + trio("IS.pbt", "pbt", "x_pbt", f0),
    ["Attributable profit"] + trio("IS.npa", "ni", "x_ni", f0), ["EPS (RMB)"] + trio("IS.eps", "eps", "x_eps", f3), ["DPS (RMB)"] + trio("IS.dps", "dps", "x_dps", f3),
    ["Capex"] + trio("S.capex_base", "capex", "x_capex", f0), ["Net debt"] + trio("BS.nd", "nd", "x_nd", f0),
    ["Number of EPS estimates", "", f0(CN["n"][0]), "", "", f0(CN["n"][1]), "", "", f0(CN["n"][2]), ""],
], [19, 9, 9, 7, 9, 9, 7, 9, 9, 7], "Our estimates; consensus means from a LinqAlpha export supplied by the reader (26-Nov-2026), basis not stated, individual estimate dates not shown. Our net debt includes leases.", bold_rows=[5, 6], font=7)
CH("chart_21_vs_consensus.png", f"Figure 16: Our EPS is {pc(-max(CN['x_eps']),0)} to {pc(-min(CN['x_eps']),0)} below consensus in every year")
P(f"Consensus is above us on every line, and the gap starts with revenue. Consensus FY26 revenue of RMB{CN['rev'][0]/1000:.1f}bn implies a fourth quarter of RMB{CN['q4_rev']/1000:.1f}bn, against RMB{CN['q4_rev25']/1000:.1f}bn in Q4 2025 and an average of RMB7.1bn a quarter so far this year. Consensus net income of RMB{CN['ni'][0]:,}m implies RMB{CN['q4_ni_ifrs']:,.0f}m in the fourth quarter if the figure is on IFRS, or RMB{CN['q4_ni_prc']:,.0f}m on the PRC basis most A-share brokers use. That compares with a RMB42m loss in Q4 2025 and our RMB{CN['q4_ours']:,.0f}m. Consensus capex of RMB{CN['capex'][0]/1000:.1f}bn for 2026 compares with RMB5.6bn spent in the first half. The export does not date the individual estimates, but gaps this size suggest many were set before the 1H26 and 9M26 results.")
P(f"The consensus lines also do not add up: EBITDA less D&A exceeds consensus EBIT by RMB{CN['c_chk'][0]/1000:.1f}-{CN['c_chk'][2]/1000:.1f}bn a year, because each line averages a different set of brokers. Consensus book value per share (RMB{CN['bps'][0]:.2f} for FY26) appears to include minority interests: total equity per share was RMB10.89 at 30 June 2026, against RMB9.18 for shareholders' equity alone. We therefore compare EPS and DPS, which every broker reports per share, and treat the other lines as indicative.")
P(f"The medium-term gap is wider. Our 2027-28E EPS is {pc(-CN['x_eps'][1],0)} to {pc(-CN['x_eps'][2],0)} below consensus because we model lower realised wind prices (down 3% in 2027E and 2% in 2028E), wind hours below 2024-25 levels, and RMB18bn of capex a year, which adds less capacity than the street's RMB21-22bn. Lower capex also means less debt: our end-2028E net debt is RMB{g('BS.nd','2028E')/1000:.0f}bn against RMB{CN['nd'][2]/1000:.0f}bn for consensus. Consensus assumes a payout of about 30%, the same as ours. Our DPS gap ({pc(-CN['x_dps'][0],0)} to {pc(-CN['x_dps'][2],0)}) is wider than the EPS gap because we apply the payout to PRC GAAP profit, which runs a few percent below IFRS, and spread it over the post-placement share count.")
H2("Estimate path and revision risk")
P(f"The next print is FY26 results in late March 2027. Our FY26E implies a fourth-quarter attributable profit of about RMB{qn[7]:,.0f}m, against minus RMB42m in Q4 2025. October generation (plus 22.6% y/y) is the main support. A year-end impairment above our RMB500m or another large tax true-up would take FY26E toward RMB3.0-3.2bn. Against consensus, revision risk leans down on every line: we expect FY26 consensus net income to move toward RMB3.5bn once brokers update for the nine-month results, and FY27-28 to fall 15-20%. Against our own numbers, it leans down for 1H27 tariffs and up for volumes. Our 1H27 view is a wind tariff of about RMB440-450/MWh including VAT, down roughly 2-4% y/y.")
eps = M["SENS.eps"]
TB("2027E EPS sensitivity (RMB): change in wind hours (rows) and wind revenue per MWh (columns)", ["Wind hours vs base"] + [pcs(v, 0) for v in eps[0][1:]],
   [[f"{int(r[0]):+d}"] + [f3(v) for v in r[1:]] for r in eps[1:]], [24, 15, 15, 15, 15, 15], "Our estimates (Sensitivity tab). Base 2027E EPS in the centre.")
P(f"Every 50 hours of wind utilisation moves 2027E EPS by about RMB0.047 (10%), and every 2% on the wind price by about RMB0.037 (8%). These two inputs explain most of the gap between our cases.")
PB()

# =====================================================================
# SCENARIOS
# =====================================================================
H1("Scenarios")
P("We do not attach probabilities to the three cases, because they show what moves the value and do not cover every outcome. The drivers differ in hours, prices, capex, impairments, subsidy collections and payout. Each case is a full run of the model.")
sc_rows = [
    ["Wind hours 2027E (model basis)", f0(M["S.wind_hrs_base"][1]), f0(M["S.wind_hrs_bull"][1]), f0(M["S.wind_hrs_bear"][1])],
    ["Wind revenue per MWh, 2027E y/y", pcs(M["S.wind_px_g_base"][1]), pcs(M["S.wind_px_g_bull"][1]), pcs(M["S.wind_px_g_bear"][1])],
    ["Wind revenue per MWh, 2028E y/y", pcs(M["S.wind_px_g_base"][2]), pcs(M["S.wind_px_g_bull"][2]), pcs(M["S.wind_px_g_bear"][2])],
    ["Capacity added per year from 2027E (GW)", f1((M["S.wind_add_base"][1] + M["S.solar_add_base"][1]) / 1000), f1((M["S.wind_add_bull"][1] + M["S.solar_add_bull"][1]) / 1000), f1((M["S.wind_add_bear"][1] + M["S.solar_add_bear"][1]) / 1000)],
    ["Capex per year from 2027E (RMB bn)", f1(M["S.capex_base"][1] / 1000), f1(M["S.capex_bull"][1] / 1000), f1(M["S.capex_bear"][1] / 1000)],
    ["Impairment per year from 2027E (RMB m)", f0(M["S.imp_base"][1]), f0(M["S.imp_bull"][1]), f0(M["S.imp_bear"][1])],
    ["Receivables change 2027E (RMB m)", f0(M["S.d_rec_base"][1]), f0(M["S.d_rec_bull"][1]), f0(M["S.d_rec_bear"][1])],
    ["Payout 2028E", pc(M["S.payout_base"][2], 0), pc(M["S.payout_bull"][2], 0), pc(M["S.payout_bear"][2], 0)],
    ["Attributable profit 2027E (RMB m)", f0(S['1']['Attributable profit 2027E']), f0(S['2']['Attributable profit 2027E']), f0(S['3']['Attributable profit 2027E'])],
    ["Attributable profit 2028E (RMB m)", f0(S['1']['Attributable profit 2028E']), f0(S['2']['Attributable profit 2028E']), f0(S['3']['Attributable profit 2028E'])],
    ["EPS 2027E (RMB)", f3(S['1']['EPS 2027E']), f3(S['2']['EPS 2027E']), f3(S['3']['EPS 2027E'])],
    ["DPS 2027E (RMB)", f3(S['1']['DPS 2027E']), f3(S['2']['DPS 2027E']), f3(S['3']['DPS 2027E'])],
    ["Gross yield on 2027E DPS at HK$5.255", pc(S['1']['Gross yield on 2027E DPS at current price']), pc(S['2']['Gross yield on 2027E DPS at current price']), pc(S['3']['Gross yield on 2027E DPS at current price'])],
    ["ROE 2028E", pc(S['1']['ROE 2028E']), pc(S['2']['ROE 2028E']), pc(S['3']['ROE 2028E'])],
    ["Net debt / EBITDA 2028E (x)", xx(S['1']['Net debt / EBITDA 2028E']), xx(S['2']['Net debt / EBITDA 2028E']), xx(S['3']['Net debt / EBITDA 2028E'])],
    ["P/B-ROE value (HK$)", f2(S['1']['P/B-ROE value per H share']), f2(S['2']['P/B-ROE value per H share']), f2(S['3']['P/B-ROE value per H share'])],
    ["DCF value, reference only (HK$)", f2(S['1']['DCF value per H share']), f2(S['2']['DCF value per H share']), f2(S['3']['DCF value per H share'])],
    ["Weighted value (HK$)", f2(S['1']['Weighted value per H share']), f2(S['2']['Weighted value per H share']), f2(S['3']['Weighted value per H share'])],
]
TB("Scenario drivers and outputs", ["", "Base", "Bull", "Bear"], sc_rows, [46, 18, 18, 18], "Our estimates (Scenarios tab, model run with each case).", bold_rows=[17])
CH("chart_17_scenarios.png", "Figure 17: Attributable profit under the three cases")
P(f"In the bull case wind hours return to about the 2025 level, realised wind prices stop falling after 2027, the government pays down RMB3bn of subsidy arrears a year, and the payout rises to 40% once capex is higher but self-funded. 2028E profit is {bn(S['2']['Attributable profit 2028E'])} and the yield on 2027E dividends at today's price is {pc(S['2']['Gross yield on 2027E DPS at current price'])}, above CLP's 4.0%. Only in this case would Longyuan's yield compete with the defensive names in our screen.")
P(f"The bear case is built line by line: wind hours stay at 1,880 (below 2026E), realised wind prices fall 5% in 2027E and 4% in 2028E, impairments run at RMB1bn a year, and receivables keep building. Attributable profit drops to {bn(S['3']['Attributable profit 2027E'])} in 2027E, ROE to {pc(S['3']['ROE 2028E'])} and net debt to EBITDA stays near {xx(S['3']['Net debt / EBITDA 2028E'])}. Our Gordon P/B value falls to HK${S['3']['P/B-ROE value per H share']:.2f} and the DCF equity value is negative. Distressed peers trade at 0.22-0.33x book, which suggests the market would find a level around HK$2.4-3.6 before those values.")
PB()

# =====================================================================
# VALUATION
# =====================================================================
H1("Valuation")
P(f"We set the target from three methods: P/B against ROE ({pc(M['I.w_pb'],0)}), peer P/B ({pc(M['I.w_ppb'],0)}) and peer P/E ({pc(M['I.w_ppe'],0)}). P/B-ROE gets the most weight because book value and ROE are the most stable anchors for a regulated-style power company and are how the Hong Kong market prices the sector. Peer multiples check it against what the market pays today. We show a DCF and a yield-based value as references and give neither any weight. At a realistic cost of capital the DCF swings too far with small changes in inputs to anchor a target, as the DCF section shows.")
TB("Valuation summary (HK$ per H share)", ["Method", "Value", "Weight", "Basis"], [
    ["P/B-ROE (Gordon growth)", f2(M["V.v_pb_hkd"]), pc(M["I.w_pb"], 0), f"Justified P/B {xx(M['V.v_pbfair'],2)} on 2027E BVPS RMB{M['V.v_bv27']:.2f}; ROE {pc(M['V.v_roes'])}, COE {pc(coe)}, g {pc(gpb)}"],
    ["Peer P/B", f2(M["V.p_pb_hkd"]), pc(M["I.w_ppb"], 0), f"Median {xx(M['V.p_pbm'],2)} (HK-listed China renewables and IPPs) on end-2026E BVPS RMB{M['V.p_bv26']:.2f}"],
    ["Peer P/E", f2(M["V.p_pe_hkd"]), pc(M["I.w_ppe"], 0), f"Median LTM P/E {xx(M['V.p_pem'])} on FY26E EPS RMB{M['V.p_eps']:.3f}"],
    ["Weighted value", f2(M["V.pt_raw"]), "100%", ""],
    ["12-month target (rounded)", f"{pt:.2f}", "", f"Implies {xx(M['V.pt_pb'],2)} end-2026E book and {xx(M['V.pt_pe'])} 2027E EPS"],
    ["Reference: DCF (FCFF)", f2(M["V.d_hkd"]), "ref.", f"WACC {pc(M['V.d_wacc'],2)}, terminal growth {pc(M['V.d_gt'])}; the price implies a WACC of {pc(M['V.d_impl'],2)}"],
    ["Reference: yield-implied value", f2(M["V.y_hkd"]), "ref.", f"2027E DPS RMB{M['V.y_dps']:.3f} at a {pc(M['V.y_req'],0)} required gross yield"],
], [26, 10, 9, 55], "Our estimates (Valuation tab).", align=["l", "r", "r", "l"], bold_rows=[4])
H2("P/B and ROE")
P(f"Our cost of equity is {pc(coe)}: a {pc(M['I.rf'])} risk-free rate (we use HKD and USD long rates because H-share buyers price off them), a beta of {M['I.beta']:.2f} and a {pc(M['I.erp'])} equity risk premium. All three are assumptions and the grid below shows how much they matter. With sustainable ROE of {pc(M['V.v_roes'])} (the average of 2027E and 2028E) and 2% long-run growth, the justified P/B is {xx(M['V.v_pbfair'],2)}. Applied to end-2027E book value of RMB{M['V.v_bv27']:.2f}, that gives RMB{M['V.v_pb_rmb']:.2f}, or HK${M['V.v_pb_hkd']:.2f}. Each percentage point of ROE is worth about HK$1.6 per share, and each point of cost of equity HK$0.7 to HK$1.0.")
CH("chart_19_pb_roe_sensitivity.png", "Figure 18: P/B-ROE value by cost of equity and sustainable ROE")
H2("Discounted cash flow (reference only)")
dn = M["V.d_nopat_row"]; dd = M["V.d_da_row"]; dc = M["V.d_capex_row"]; dw = M["V.d_wc_row"]; df = M["V.d_fcff_row"]
TB("FCFF and equity bridge (RMB m)", ["", "2027E", "2028E", "2029E", "2030E"], [
    ["EBIT after tax"] + [f0(v) for v in dn], ["Add D&A and impairment"] + [f0(v) for v in dd], ["Less capex"] + [f0(v) for v in dc],
    ["Less increase in receivables"] + [f0(v) for v in dw], ["Free cash flow to the firm"] + [f0(v) for v in df],
    ["PV of FCFF 2027E-30E", f0(M["V.d_pv"]), "", "", ""], ["PV of terminal value", f0(M["V.d_tv"]), "", "", ""], ["Enterprise value", f0(M["V.d_ev"]), "", "", ""],
    ["Less net debt incl. leases (end-2026E)", f0(M["V.d_nd"]), "", "", ""], ["Less non-controlling interests (book)", f0(M["V.d_nci"]), "", "", ""],
    ["Add associates (book) and placement proceeds", f0(M["V.d_assoc"] + M["V.d_raise"]), "", "", ""], ["Equity value", f0(M["V.d_eq"]), "", "", ""],
    ["Per share (RMB / HK$)", f"{M['V.d_rmb']:.2f} / {M['V.d_hkd']:.2f}", "", "", ""],
], [40, 15, 15, 15, 15], f"Our estimates. WACC {pc(M['V.d_wacc'],2)}: 50% equity at {pc(coe)} and 50% debt at {pc(M['I.kd'])} before 23% tax.", bold_rows=[4, 11])
roic27 = M["V.d_nopat_row"][0] / (g("BS.nd", "2026E") + g("BS.se", "2026E") + g("BS.nci", "2026E"))
roic28 = M["V.d_nopat_row"][1] / (g("BS.nd", "2027E") + g("BS.se", "2027E") + g("BS.nci", "2027E"))
P(f"We use a WACC of {pc(M['V.d_wacc'],1)}: an {pc(coe)} cost of equity and a {pc(M['I.kd'])} pre-tax cost of debt (our {pc(M['I.rf'])} risk-free rate plus 100 basis points), weighted 50:50. Longyuan actually borrows onshore at about 2.2%, but that rate reflects RMB interest rates, which our HKD-based cost of equity does not use; pricing both off the same base rate keeps them consistent. The 50% debt weight is close to the 54% of peers such as CR Power and Jingneng.")
P(f"At {pc(M['V.d_wacc'],1)} the DCF gives a negative equity value: enterprise value of {bn(M['V.d_ev'],0)} against {bn(-M['V.d_nd'],0)} of net debt at end-2026E and {bn(-M['V.d_nci'],0)} of minority interests, or minus HK${-M['V.d_hkd']:.2f} per share. The negative value comes from low returns: our after-tax return on invested capital (operating profit after tax over net debt plus total equity) is {pc(roic27)} in 2027E and {pc(roic28)} in 2028E, about half the cost of capital, so on a cash-flow basis new investment does not earn its keep. The DCF value turns positive only at a WACC of {pc(M['V.d_zero'],2)} or less with 1% terminal growth, and the current H-share price is matched at a WACC of {pc(M['V.d_impl'],2)}. In our reading the market prices Longyuan on book value and dividends, and discounted cash flow cannot support today's price at a cost of capital we consider realistic, so the DCF carries no weight. It does show how exposed the equity is to the cost of money: higher rates would raise both the discount rate and the interest bill on RMB150bn of debt.")
CH("chart_18_dcf_sensitivity.png", "Figure 19: DCF value per H share by WACC and terminal growth (reference only)")
H2("Peer multiples and the yield check")
P(f"The median HK-listed China renewable and IPP trades at {xx(M['V.p_pbm'],2)} latest book and {xx(M['V.p_pem'])} LTM earnings. On Longyuan's end-2026E book that gives HK${M['V.p_pb_hkd']:.2f}, and on FY26E EPS HK${M['V.p_pe_hkd']:.2f}. The P/E value is lower because, in our view, Longyuan's 2026 earnings are further below trend than most peers' LTM earnings. For an income buyer who wants a 5% gross yield, the 2027E dividend of RMB{M['V.y_dps']:.3f} supports only HK${M['V.y_hkd']:.2f}, well below the share price, so today's price rests on recovery and book value.")
CH("chart_20_football_field.png", "Figure 20: The weighted methods cluster around the current price; the DCF sits well below it")
H2("Target and rating")
P(f"The weighted value is HK${M['V.pt_raw']:.2f}, which we round to a 12-month target of HK${pt:.2f}. That implies {xx(M['V.pt_pb'],2)} end-2026E book and {xx(M['V.pt_pe'])} 2027E earnings. With a {pc(M['V.pt_yld'])} prospective yield, the expected total return is {pc(tsr)}, inside our Hold band. The rating would move to Buy if the price fell below about HK${buy_below:.2f} with the target unchanged, or if a higher payout or a firmer tariff outlook lifted the target above about HK$5.90.")
PB()

# =====================================================================
# COMPS
# =====================================================================
H1("Comparable companies")
P("The peer group covers the listed Chinese power companies an investor in Longyuan would weigh against it, plus three Hong Kong utilities (CLP, Power Assets and Hong Kong and China Gas) as a benchmark for defensive income. P/E and yields use reported FY25 figures and each company's last two reported halves for LTM; consensus covers Longyuan only in this report, so peer multiples stay on reported figures. Book values exclude perpetual securities where companies book them inside shareholders' equity.")
crow = []
for r in M["COMPS"]:
    crow.append([r[0], r[1], f"{r[3]:.3f}" if r[3] < 10 else f"{r[3]:.2f}", fmt_or(r[15], xx), fmt_or(r[16], xx), fmt_or(r[17], pc), fmt_or(r[18], lambda v: pc(v, 0)),
                 fmt_or(r[19], pcs), fmt_or(r[20], lambda v: xx(v, 2)), (pc(r[12], 0) if isinstance(r[12], (int, float)) else "n.a.")])
stats = [s for s in M["COMPS_STATS"] if s[0] in ("Max", "75th percentile", "Median", "25th percentile", "Min")][:5]
for s in stats:
    crow.append(["China renewables & IPPs (HK): " + s[0].lower(), "", "", fmt_or(s[15], xx), fmt_or(s[16], xx), fmt_or(s[17], pc), fmt_or(s[18], lambda v: pc(v, 0)), fmt_or(s[19], pcs), fmt_or(s[20], lambda v: xx(v, 2)), ""])
TB("Comparable companies (prices 26-Nov-2026)", ["Company", "Ticker", "Price", "P/E FY25", "P/E LTM", "Yield", "Payout", "1H26 EPS y/y", "P/B", "Gearing"], crow,
   [24, 10, 7, 8, 8, 7, 7, 9, 7, 8], "IBKR (A-shares delayed); FY25 results and 1H26 interim announcements on HKEXnews; Yangtze, Three Gorges Renewables and CNNP from secondary summaries. Gearing definitions differ: ND/(ND+E) for most; liabilities/assets for Huaneng and Concord; Power Assets is net cash. 'n.m.' = negative LTM EPS.", font=7)
CH("chart_15_peer_pb.png", "Figure 21: Price to book across the peer group")
P("Renewable pure plays are cheapest on book (Datang Renewable 0.26x, Concord 0.22x, Jingneng 0.33x, Xinyi Energy 0.40x) because their profits are falling fastest. We think the market also doubts their book values after recent impairments. The thermal-heavy IPPs trade higher (CR Power 0.84x, Huaneng 1.20x); lower coal costs lifted their 2025 profits, and Huaneng's attributable profit rose 43% that year. The defensive group trades at 1.2-2.3x book and 15-24x FY25 earnings for yields of 2-5%, which is what investors pay for earnings that are still growing; Hong Kong and China Gas is at the top of both ranges. Longyuan, at 0.49x book and 10.3x LTM earnings, is priced between the renewable pure plays and the IPPs. That matches its position: a stronger balance sheet and better sites than the small renewables, without the thermal cash flows of the IPPs.")
P(f"Longyuan's A shares trade at RMB{M['I.px_a']:.2f}, {pc(ah,0)} above the H shares after currency conversion. The gap is wide even by A/H standards, and it explains why the company is raising equity in Shenzhen: RMB5bn at the H-share price would take about 1.1bn new shares, against about 435m at our assumed A-share issue price. For an H-share buyer, the discount is a source of potential return only if something forces the gap to close, such as a buyback, a privatisation of the H shares or Southbound buying. We have no evidence of any of these and do not include them in our target.")
PB()

# =====================================================================
# RISKS
# =====================================================================
H1("Risks")
H2("Risks to the downside")
risks_down = [
    "Tariffs fall faster than we model. More of Longyuan's output now clears in provincial spot markets, and new projects earn auction prices. Every 2% on 2027E wind revenue per MWh is worth about RMB0.037 of EPS. Midday solar prices are the most exposed, as more solar connects.",
    "Curtailment keeps rising. National wind hours fell 170 in 1H26, faster than Longyuan's 120. If grid build-out and storage lag new capacity, hours stay low even when the wind returns. Each 50 hours is about RMB0.047 of 2027E EPS.",
    "Weather. Wind speed at the company's sites varies by 0.1-0.2 m/s a year, and that alone moved hours by more than 100 in each of 2024, 2025 and 1H26.",
    "Leverage and refinancing. Net debt is 6.7x EBITDA in FY26E and about RMB59bn of borrowings is due within a year. CHN Energy's support and the domestic bond market have made refinancing routine, but a rise in rates would cut straight into profit: 50 basis points on RMB150bn is about RMB0.75bn before tax.",
    "Subsidy receivables. RMB46.9bn of receivables carry no due date. Slower collection means more debt and more interest. Older wind farms also lose subsidy as they hit their lifetime hour caps, which pushes realised prices down.",
    "Impairments. Longyuan wrote down RMB2.2bn of non-current assets in 2023 and RMB1.0bn in 2024. Lower market prices could prompt more, especially on older or curtailed projects. We assume RMB500m in FY26E and RMB400m a year after that.",
    "Dilution beyond the planned placement. The general mandate allows up to 30% of share capital (2.5bn shares). We assume only the RMB5bn placement.",
    "Dividend policy. The 2025-27 plan is a 30% floor, and the board paid no interim dividend for 2026. A cut below 30% would need a new plan, but the dividend falls with profit.",
    "Tax and policy changes. The 2026 VAT refund cut takes about RMB0.5-0.6bn a year out of other income on our numbers. Further changes to subsidies, mechanism prices or green-certificate rules could do the same.",
    "Related-party dealings and overseas assets. Purchases, financing and asset acquisitions with CHN Energy are frequent. They are disclosed and approved as connected transactions, but they give the parent influence over returns. The Ukrainian wind farm (77 MW) has been offline all of 2026.",
]
BUL(risks_down)
H2("Risks to the upside")
BUL([
    "A sustained recovery in wind resources, as October's generation suggests, would add 100-150 hours and about RMB0.10-0.14 of EPS.",
    "Faster subsidy settlement. Any programme to clear the national fund's arrears would cut debt and interest quickly; RMB10bn collected saves about RMB0.2bn of interest a year.",
    "A higher payout once capex falls, as China Power did when it lifted its payout to 70%.",
    "Higher green-certificate and green-power prices as consumption targets tighten under the June 2026 rules.",
    "Corporate action on the A/H gap, such as H-share buybacks, which we do not model.",
])
PB()

# =====================================================================
# CATALYSTS, MONITORING, CLAIMS
# =====================================================================
H1("Catalysts, monitoring and falsifiable claims")
TB("Catalyst calendar", ["Date", "Event", "Status", "What we will look for"], [
    ["Early Dec 2026", "November generation announcement", "Expected (monthly, around the 8th)", "Whether wind generation stays up after October's +15%"],
    ["15 Dec 2026", "Extraordinary meeting to extend the placement authority", "Confirmed (notice 23-Nov-2026)", "Approval; any change to size or use of proceeds"],
    ["By Aug 2027", "A-share placement priced", "Expected (CSRC approval valid 12 months from 21-Aug-2026)", "Issue price relative to book value (RMB9.3) and the H price"],
    ["Late Mar 2027", "FY26 results and final dividend", "Expected (FY25 results were 31-Mar-2026)", "Fourth-quarter profit; impairments; payout above or at 30%"],
    ["Late Apr 2027", "1Q27 results (A-share quarterly)", "Expected", "Wind hours and tariff trend"],
    ["Late Aug 2027", "1H27 interim results", "Expected", "Wind tariff including VAT vs RMB457 in 1H26; interim dividend"],
], [14, 32, 26, 28], "Company announcements; dates marked expected follow the company's past pattern.", align=["l", "l", "l", "l"])
TB("Monitoring list", ["Metric", "Threshold", "Source", "Window", "If crossed", "If not"], [
    ["Wind generation y/y, Nov-Dec 2026", "Above +5% for both months", "Monthly HKEX generation announcements", "Dec 2026 to Jan 2027", "Raise FY26E-27E hours; move toward bull case", "Keep base; Q4 profit at risk"],
    ["Wind on-grid tariff incl. VAT, 1H27", "Below RMB435/MWh (-5% y/y)", "1H27 interim report", "Late Aug 2027", "Cut 2027E-28E prices; lower target", "Keep base"],
    ["Trade receivables", "Below RMB43bn at any reporting date", "Interim or annual report", "Mar or Aug 2027", "Model faster subsidy collection; debt and target up", "Keep base"],
    ["Payout ratio for FY26", "Above 30% of PRC GAAP profit", "FY26 results announcement", "Late Mar 2027", "Review yield case; possible upgrade", "Income case unchanged"],
    ["Placement issue price", "Below RMB9.3 (end-2026E book per share)", "Issuance announcement", "By Aug 2027", "Placement dilutes book; lower target", "Book accretion holds"],
    ["Net debt / EBITDA", "Above 7.0x at FY26", "FY26 annual report", "Late Mar 2027", "Re-underwrite balance sheet; bear case weight up", "Keep base"],
    ["Consensus FY26 EPS", "RMB0.43 or below (within 4% of ours)", "Consensus provider (LinqAlpha export or similar)", "Dec 2026 to Mar 2027", "Revisions largely done; review Buy trigger", "Expect cuts at FY26 results; stay Hold"],
], [20, 16, 18, 13, 18, 15], "Our judgement.", align=["l"] * 6, font=7)
TB("Falsifiable claims", ["Claim", "Evidence today", "Test metric", "Falsifier", "Time to knowable"], [
    ["FY26 attributable profit is RMB3.3-3.6bn, with a profitable fourth quarter, and consensus (RMB4.08bn) falls toward it", "9M26 RMB3.0bn; October generation +22.6%; consensus needs a RMB1.1bn+ Q4", "FY26 IFRS attributable profit", "FY26 below RMB3.0bn (Q4 loss again)", "Late Mar 2027"],
    ["Wind price erosion slows to about 3% in 2027", "-13% in 2025, -3.3% in 9M26", "1H27 wind tariff incl. VAT", "Below RMB435/MWh", "Late Aug 2027"],
    ["Capex stays near RMB15-18bn and free cash flow after interest is positive", "1H26 capex -53%; 2026 additions behind plan", "FY26 capex and operating cash flow less interest paid", "FY26 capex above RMB20bn", "Late Mar 2027"],
    ["The placement adds to book value per share", "A share at RMB13.54; floor 80% of 20-day average", "Issue price vs book value per share", "Issue below RMB9.3", "By Aug 2027"],
], [24, 22, 18, 18, 18], "Our judgement.", align=["l"] * 5, font=7)
P(f"Action for your brief: put Longyuan on a watchlist and leave it out of the defensive-income portfolio for now. The trigger to buy is a price below about HK${buy_below:.2f} or a payout increase, and the proof to wait for is the FY26 fourth quarter and the 1H27 tariff. For the income allocation itself, CLP, Yangtze Power and CGN Power pass the screen, and Power Assets passes on yield and balance sheet; each needs its own work on valuation before you act, which this report does not provide. We have no information on your holdings or position sizes, so we make no sizing suggestion.")
PB()

# =====================================================================
# APPENDIX: FINANCIAL STATEMENTS
# =====================================================================
H1("Appendix A: Financial statements")
hdr8 = ["RMB m"] + Y
W8 = [28] + [9] * 8
def row(lab, k, fmt=f0, cols=Y):
    return [lab] + [fmt(g(k, y)) if isinstance(g(k, y), (int, float)) else "" for y in cols]
TB("Income statement", hdr8, [
    row("Wind segment revenue", "IS.wrev"), row("Solar segment revenue", "IS.srev"), row("Other revenue", "IS.orev"), row("Revenue", "IS.rev"), row("Revenue growth", "IS.rev_g", pcs),
    row("Other net income", "IS.othinc"), row("Depreciation and amortisation", "IS.da"), row("Personnel costs", "IS.pers"), row("Repairs and maintenance", "IS.rm"),
    row("Administration", "IS.adm"), row("Impairment, non-current assets", "IS.impn"), row("Impairment, financial assets", "IS.impf"), row("Other operating expenses", "IS.oox"),
    row("Operating profit (EBIT)", "IS.ebit"), row("EBITDA", "IS.ebitda"), row("Net finance expenses", "IS.nfin"), row("Share of associates", "IS.assoc"),
    row("Profit before tax", "IS.pbt"), row("Income tax", "IS.taxx"), row("Discontinued operations", "IS.np_d"), row("Profit for the year", "IS.np"),
    row("Other equity holders", "IS.np_oe"), row("Non-controlling interests", "IS.np_nci"), row("Attributable profit", "IS.npa"), row("EPS (RMB)", "IS.eps", f3),
    row("DPS (RMB)", "IS.dps", f3), row("BVPS (RMB)", "IS.bvps", f2), row("ROE", "IS.roe", pc)], W8, "Company filings; our estimates.", bold_rows=[3, 13, 17, 23], font=7)
TB("Balance sheet", hdr8, [
    row("Net fixed assets", "BS.nfa"), row("Associates and JVs", "BS.inv_a"), row("Other non-current assets", "BS.onca"), row("Trade receivables", "BS.rec"),
    row("Other current assets", "BS.oca"), row("Cash", "BS.cash"), row("Total assets", "BS.ta"), row("Borrowings", "BS.borr"), row("Lease liabilities", "BS.lease"),
    row("Payables and other current liabilities", "BS.pay"), row("Other non-current liabilities", "BS.oncl"), row("Total liabilities", "BS.tl"),
    row("Shareholders' equity", "BS.se"), row("Non-controlling interests", "BS.nci"), row("Total liabilities and equity", "BS.tle"),
    row("Net debt incl. leases", "BS.nd"), row("Net gearing", "BS.gear", pc), row("Net debt / EBITDA (x)", "BS.nd_ebitda", lambda v: f"{v:.1f}")], W8,
   "Company filings (condensed); our estimates. Borrowings balance the sheet in projections.", bold_rows=[6, 11, 14], font=7)
TB("Cash flow", hdr8, [
    row("Operating cash flow", "CF.cfo"), row("Capex", "CF.cf_capex"), row("Free cash flow", "CF.fcf"), row("Equity raised", "CF.cf_raise"),
    row("Dividends to shareholders", "CF.cf_div"), row("Dividends to minorities", "CF.cf_ncidiv"), row("Change in borrowings", "CF.cf_debt")], W8,
   "Company filings: history shows reported lines only, with operating cash flow before interest paid (RMB3.3-3.6bn a year, in financing). Projections are after interest.", bold_rows=[2], font=7)
PB()

# =====================================================================
# APPENDIX: SOURCES AND METHOD
# =====================================================================
H1("Appendix B: Sources")
src = [
    ["China Longyuan 2025 Annual Report", "8-Apr-2026", "https://www.hkexnews.hk/listedco/listconews/sehk/2026/0408/2026040802276.pdf"],
    ["China Longyuan 2026 interim results / report", "27-Aug-2026", "https://www.hkexnews.hk/listedco/listconews/sehk/2026/0827/2026082702125.pdf"],
    ["China Longyuan results for nine months to 30-Sep-2026", "29-Oct-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1029/2026102901709.pdf"],
    ["China Longyuan power generation for October 2026", "9-Nov-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1109/2026110900947.pdf"],
    ["China Longyuan circular: extension of A-share placement authority", "23-Nov-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1123/2026112300670.pdf"],
    ["China Longyuan acquisition of 49% of Guangdong Guoneng Longyuan", "29-Oct-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1029/2026102901759.pdf"],
    ["China Longyuan FY2024 results announcement", "28-Mar-2025", "https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0328/2025032804484.pdf"],
    ["China Longyuan 2025-2027 cash dividend plan", "28-Mar-2025", "https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0328/2025032804738.pdf"],
    ["China Longyuan 2024 Annual Report", "25-Apr-2025", "https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0425/2025042502253.pdf"],
    ["Datang Renewable FY25 / 1H26", "27-Mar / 27-Aug-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0827/2026082701473.pdf"],
    ["Jingneng Clean Energy FY25 / 1H26", "27-Mar / 28-Aug-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0828/2026082803544.pdf"],
    ["Xinyi Energy FY25 / 1H26", "27-Feb / 31-Jul-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0731/2026073100622.pdf"],
    ["Concord New Energy FY25 / 1H26", "26-Mar / 27-Aug-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0827/2026082700770.pdf"],
    ["China Power International FY25 / 1H26", "20-Mar / 20-Aug-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0820/2026082001625.pdf"],
    ["China Resources Power FY25 / 1H26", "18-Mar / 26-Aug-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0826/2026082600195.pdf"],
    ["Huaneng Power International FY25 / 1H26", "24-Mar / 18-Aug-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0818/2026081801927.pdf"],
    ["Huadian Power International FY25 / 1H26", "26-Mar / 27-Aug-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0827/2026082700682.pdf"],
    ["CGN Power FY25 / 1H26", "25-Mar / 25-Aug-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0825/2026082500979.pdf"],
    ["CLP Holdings FY25 / 1H26", "26-Feb / 6-Aug-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0806/2026080600235.pdf"],
    ["Hong Kong and China Gas FY25 / 1H26 (price: 26-Nov-2026 close)", "20-Mar / 18-Aug-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0818/2026081800365.pdf"],
    ["Jiangyin Sulong disposal: tender announcement", "27-Jun-2024", "https://www1.hkexnews.hk/listedco/listconews/sehk/2024/0627/2024062701402.pdf"],
    ["Jiangyin Sulong disposal: result of tender", "23-Aug-2024", "https://www1.hkexnews.hk/listedco/listconews/sehk/2024/0823/2024082301900.pdf"],
    ["Longyuan results announcements FY2019-FY2023 (coal segment history)", "Mar 2020 to Mar 2024", "https://www1.hkexnews.hk/listedco/listconews/sehk/2024/0327/2024032701741.pdf"],
    ["Power Assets FY25 / 1H26", "18-Mar / 12-Aug-2026", "https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0812/2026081200404.pdf"],
    ["China Yangtze Power FY25 annual report (LSE RNS)", "Apr-2026", "https://www.londonstockexchange.com/news-article/CYPC/2025-annual-report/17571749"],
    ["Yangtze Power 1H26 (secondary summary)", "Sep-2026", "https://m.gelonghui.com/news/5306928"],
    ["Three Gorges Renewables FY25 (secondary summary)", "30-Apr-2026", "https://finance.sina.cn/2026-04-30/detail-inhwfayr0643229.d.html"],
    ["Three Gorges Renewables 1H26 (secondary summary)", "Sep-2026", "https://m.gelonghui.com/news/5305891"],
    ["CNNP FY25 (secondary summary)", "Apr-2026", "https://paper.cnstock.com/html/2026-04/30/content_2211649.htm"],
    ["Longyuan 3Q26 PRC GAAP figures and broker forecast (press)", "29-Oct-2026", "http://stock.10jqka.com.cn/20261029/c681255829.shtml"],
    ["Longyuan consensus estimates (LinqAlpha export supplied by the reader)", "26-Nov-2026", "CSV export; broker means, 14 EPS estimates for FY26-27, 13 for FY28, 2 for FY29-30"],
    ["Prices and 52-week ranges", "26-Nov-2026", "Interactive Brokers market data"],
    ["FX (ECB reference rate)", "25-Nov-2026", "https://api.frankfurter.app/latest?from=HKD&to=CNY"],
]
TB("Documents and data", ["Source", "Date", "Location"], src, [38, 16, 46], "Peer rows link to the 1H26 interim announcement; the FY25 results announcement for each is on HKEXnews under the same stock code.", align=["l", "l", "l"], font=7)
H1("Appendix C: Method and disclosures")
P("Evidence labels. 'Reported' figures come from company filings. Statements of plans, quotas and market positions are the company's own ('management statement'). Forecasts, valuations and derived ratios are our estimates from the model. Consensus figures are the mean of the brokers in the reader-supplied LinqAlpha export, with the estimate count shown wherever they appear. Inputs chosen without direct evidence (cost of equity components, long-run growth, impairment run-rate, placement price) are marked as assumptions in the model, with sensitivities.")
P("Definitions. LTM EPS is FY2025 EPS less 1H2025 plus 1H2026, per company. Yields are gross, on FY2025 dividends per share, converted to the trading currency at the ECB rate. NTM (next twelve months) figures time-weight FY2026 and FY2027 from the price date: 35/365 of FY2026 plus 330/365 of FY2027. Model-basis hours are generation divided by average consolidated capacity. EBITDA adds back depreciation, amortisation and non-current asset impairment. Net debt includes lease liabilities.")
P("Rating definitions. Buy: expected total return above 15% over 12 months. Hold: between minus 10% and plus 15%. Sell: below minus 10%. Expected total return is the gap to the target plus the prospective gross dividend yield.")
P("This report was prepared by Claude, an AI model, at the request of the reader, from public filings and market data available on 26 November 2026. It is research for the reader's own review and is not investment advice, a solicitation, or a publication of a licensed research provider. The author holds no position. Figures can contain errors; check load-bearing numbers against the filings before acting.")

from report_content import *

# =====================================================================
# COMPANY OVERVIEW
# =====================================================================
H1("Company overview")
H2("History and ownership")
P("Longyuan was founded in 1993 and describes itself as the earliest specialised wind developer in China. It listed H shares on the Main Board of the Hong Kong Stock Exchange in 2009. In January 2022 it listed A shares in Shenzhen (001289 CH) through a share-swap absorption of Inner Mongolia Pingzhuang Energy, combined with asset sales and purchases, which made it the first central state-owned new-energy generator with both A and H listings. The parent and ultimate controlling shareholder is China Energy Investment Group (CHN Energy), which is controlled by SASAC and held about 58.72% of the issued shares directly and indirectly at the 2025 annual report date. The share capital is 8,359.8m shares: 5,041.9m A shares and 3,317.9m H shares.")
P("Longyuan left coal in 2024. It sold its 27% stake in Jiangyin Sulong Heat and Power (1,215 MW of coal plus 26 MW of solar) by public tender, and it lost control of Nantong Tianshenggang Power (660 MW) when a voting agreement with another shareholder ended; it still owns 31.94% of Nantong as an associate. The coal segment is reported as a discontinued operation, and the next section covers what the plants were worth and what they earned. Since then Longyuan has been a pure wind and solar generator, with 6.1 MW of other renewables. It also sells technical services across the project lifecycle (consulting, design, predictive maintenance, power forecasting, carbon asset management) to other CHN Energy units and third parties, but these are small next to electricity sales.")
H2("Assets today")
P(f"At 30 September 2026 consolidated capacity was 48,043 MW: 33,050 MW of wind and 14,987 MW of solar, spread across 32 Chinese provinces and regions plus Canada (99 MW), South Africa (245 MW) and Ukraine (77 MW). The Ukrainian project has produced nothing in 2026 because the local grid substation is damaged. Wind made up 86% of 2025 revenue and solar 13%. Solar is growing faster: it was 7% of generation in 2023 and 22% in the first nine months of 2026.")
P("The development pipeline includes large desert bases in Ningxia (Tengger) and Gansu (Badain Jaran), the 500 MW Hainan Dongfang CZ8 offshore wind farm, offshore development rights in Jiangsu, and the 1 GW Shapotou wind project supplying the Ningxia-Hunan UHV line. The company won 8.63 GW of development quotas in 2025. Overseas, it has pre-qualified for a 2.2 GW wind project in Saudi Arabia and signed a memorandum of understanding with Eskom in South Africa.")
CH("chart_02_capacity_mix.png", "Figure 4: Capacity grows about 4 GW a year in our base case, with solar taking a rising share")
H2("Management")
P("Gong Yufei (born 1971) is Chairman, Party Secretary and an executive director. He studied engineering at Shandong Institute of Mining and Technology and holds an MBA from Shandong University. His career has been inside the Guohua and CHN Energy system: general manager and chairman of Shandong Guohua ERA Investment and Development, head of the Shandong branch of Guohua Energy Investment, general manager of its project construction department, and deputy general manager of CHN Energy Properties. He was previously Longyuan's president.")
P("Wang Liqiang (born 1971) is President, deputy Party Secretary and an executive director, appointed in June 2024. He holds a master's degree in engineering from North China Electric Power University and is a senior engineer. He came up through GD Power Development (Handan Thermal Power Plant, then general manager of GD Inner Mongolia Jingyang Energy), then ran procurement at China Guodian and CHN Energy, served as deputy general manager of CHN Energy Hebei Electric Power, and was deputy head of CHN Energy's organisation and human resources department.")
P("Both executives are career CHN Energy managers, which is normal for a central SOE subsidiary. Strategy is set within the parent's five-year plan, and the 2026 targets in the annual report are 4.5 GW of construction starts and 4.5 GW brought into operation, under a 'Management Enhancement Year' programme. Several directors changed in October 2025, including the appointment of an employee director. For outside shareholders, the practical consequences are a dividend policy set at the 30% floor while capex is high, related-party purchasing and financing with CHN Energy entities (disclosed as continuing connected transactions), and occasional acquisitions of assets from the parent.")
PB()


# =====================================================================
# COAL EXIT
# =====================================================================
H1("The 2024 coal exit: values and earnings")
H2("What left the group, and to whom")
P("Longyuan consolidated two coal-fired heat and power companies in Jiangsu even though it held minority stakes in both: 27% of Jiangyin Sulong and 31.94% of Nantong Tianshenggang (Nantong Tiandian). Voting agreements with other shareholders gave it control. The company says the exit fulfils CHN Energy's 2021 undertaking to end the overlap between Longyuan and the parent's own thermal power business. Neither plant went to CHN Energy. Jiangyin Power Investment, an existing 30.3% shareholder owned by the state-assets office of the Jiangyin city government, won the public tender on the China Beijing Equity Exchange at the minimum price of RMB1,319m in August 2024. Nantong was not sold: Longyuan and another shareholder ended their voting agreement in October 2024, so Longyuan lost control and now carries its 31.94% as an associate.")
P("The only recent sale to CHN Energy was a different asset. In November 2025 Longyuan transferred its 30% stake in the loss-making turbine maker Guodian United Power to a CHN Energy subsidiary for RMB1, against a negative appraised equity value.")
ce = {k[3:]: v for k, v in M.items() if k.startswith("CE.")}
TB("Disposal valuation (RMB m)", ["", "Jiangyin Sulong", "Nantong Tiandian"], [
    ["How it left the group", "27% sold by public tender (Aug 2024)", "Control lost (Oct 2024); 31.94% kept"],
    ["Counterparty", "Jiangyin Power (Jiangyin city SASAC)", "None"],
    ["Capacity (MW)", f1(ce["ce_cap"][0]), f0(ce["ce_cap"][1])],
    ["Longyuan's stake", pc(ce["ce_stake"][0], 0), pc(ce["ce_stake"][1], 2)],
    ["Value of the stake", f"{f0(ce['ce_val'][0])} (cash)", f"{f0(ce['ce_val'][1])} (fair value retained)"],
    ["Implied value of 100% equity", f0(ce["ce_val100"][0]), f0(ce["ce_val100"][1])],
    ["Independent appraisal, 100% (asset-based, 30-Jun-2023)", f0(ce["ce_appr"][0]), "n/a"],
    ["Net assets, 100%", f"{f0(ce['ce_na'][0])} (end-2023)", f"{f0(ce['ce_na'][1])} (end-2024)"],
    ["Net profit, 100%", f"{f0(ce['ce_np'][0])} (FY2023)", f"{f0(ce['ce_np'][1])} (FY2025)"],
    ["Implied P/B", xx(ce["ce_pb"][0], 2), xx(ce["ce_pb"][1], 2)],
    ["Implied P/E", xx(ce["ce_pe"][0]), xx(ce["ce_pe"][1])],
    ["Implied equity value per MW (RMB m)", f2(ce["ce_mw"][0]), f2(ce["ce_mw"][1])],
], [40, 30, 30], "HKEX announcements of 27-Jun-2024 and 23-Aug-2024; FY24 results note 4; 2025 Annual Report note 21. Jiangyin figures are PRC GAAP and its profit includes investment income from stakes in offshore wind, distributed solar and a private fund.", align=["l", "l", "l"])
P(f"The price for Jiangyin was set by an asset-based appraisal of RMB4,886m for the whole company, which is {xx(ce['ce_pb'][0],2)} its end-2023 net assets and {xx(ce['ce_pe'][0])} its 2023 profit. Nantong's retained stake was marked at RMB1,230m when Longyuan lost control, implying RMB3,849m for the whole company, or {xx(ce['ce_pb'][1],2)} its end-2024 book value. On its 2025 profit of RMB150m that is {xx(ce['ce_pe'][1],0)} earnings. Both values are well above the {xx(ce['ce_lypb'],2)} end-2026E book at which Longyuan's own H shares trade: coal plants changed hands at 1.3-1.4 times book in 2024, while the market values Longyuan's wind and solar book at less than half.")
TB("Accounting for the exit in 2024 (RMB m)", ["", "RMB m"], [
    ["Cash consideration for Jiangyin", f0(ce["ce_cons"])], ["Fair value of the Nantong stake retained", f0(ce["ce_fvret"])],
    ["Less: book value of net assets attributable to shareholders", f0(ce["ce_book"])], ["Gain before tax", f0(ce["ce_gain"])],
    ["Tax on the gain", f0(ce["ce_gtax"])], ["Gain after tax", f0(ce["ce_gnet"])],
    ["Net cash received (after cash held by Jiangyin)", f0(ce["ce_cash"])], ["Borrowings removed from the balance sheet", f0(ce["ce_debt"])],
], [70, 30], "FY24 results note 4.", bold_rows=[3, 5])
P(f"The exit added RMB{ce['ce_gnet']:,.0f}m to 2024 profit after tax. Including the gain, the company reports RMB{ce['cs_npa'][6]:,.0f}m of 2024 coal profit attributable to shareholders, {pc(ce['cs_npash'][6])} of the group total. Excluding it from the 2024 base, FY25 attributable profit fell about 22%, against the reported 28%. Longyuan still books its share of Nantong's profit as associate income: Nantong earned RMB150m in 2025, so the 31.94% share is about RMB48m, and it paid Longyuan a RMB13m dividend.")
H2("What the coal plants earned")
cy = ["2018", "2019", "2020", "2021", "2022", "2023", "2024*"]
def cfmt(v, f):
    return f(v) if isinstance(v, (int, float)) else "n.d."
TB("Coal segment contribution (RMB m)", ["", *cy], [
    ["Coal segment revenue"] + [cfmt(v, f0) for v in ce["cs_rev"]],
    ["  of which coal trading"] + [cfmt(v, f0) for v in ce["cs_trade"]],
    ["Coal segment operating profit"] + [cfmt(v, f0) for v in ce["cs_op"]],
    ["Group revenue (as first reported)"] + [cfmt(v, f0) for v in ce["g_rev"]],
    ["Group operating profit (as first reported)"] + [cfmt(v, f0) for v in ce["g_op"]],
    ["Coal share of group revenue"] + [cfmt(v, pc) for v in ce["cs_revsh"]],
    ["Coal share of group operating profit"] + [cfmt(v, pc) for v in ce["cs_opsh"]],
    ["Coal net profit (2024 incl. disposal gain)"] + [cfmt(v, f0) for v in ce["cs_np"]],
    ["  attributable to Longyuan shareholders"] + [cfmt(v, f0) for v in ce["cs_npa"]],
    ["Coal share of group attributable profit"] + [cfmt(v, pc) for v in ce["cs_npash"]],
], [30, 10, 10, 10, 10, 10, 10, 10], "Results announcements for FY2019 to FY2024 (segment data; group figures as first reported, before restatements); FY24 results note 4. *2024 runs to the disposal dates (September and October). n.d. = not disclosed.", bold_rows=[2, 8], font=7)
CH("chart_22_coal_contribution.png", "Figure 0: The coal segment was a quarter of revenue but a twentieth of operating profit")
P(f"From 2018 to 2023 the coal segment was 22% to 34% of group revenue but only 3% to 6% of operating profit, between RMB351m and RMB570m a year. More than half of its revenue in 2021-22 came from coal trading, which passes through at thin margins. Longyuan's shareholders kept only about a quarter of the profit: in 2023 the segment earned RMB254m after tax, of which RMB67m ({pc(ce['cs_ecshare'][5],0)}) was attributable to Longyuan, about 1% of group attributable profit, because minority shareholders owned 73% of Jiangyin and 68% of Nantong. The company did not disclose the attributable share before 2023. The exit cost Longyuan very little recurring profit. It also removed coal-price exposure and RMB1.9bn of borrowings from the balance sheet, and turned a business that was hard to value into cash and an associate stake at prices above book.")
PB()

# =====================================================================
# INDUSTRY AND POLICY
# =====================================================================
H1("Industry and policy")
H2("Supply is outrunning demand")
P("China added wind and solar capacity much faster than power demand grew. National consumption rose 5.0% in 2025 to 10,368 TWh, while installed wind capacity rose 22.9% to 640 GW and solar 35.4% to 1,200 GW, according to NEA and CEC data quoted by Longyuan. Wind generation grew 13.1% and solar 39.8%, so average hours fell: grid-connected wind ran 1,979 hours in 2025 (minus 148) and solar 1,088 (minus 113). The gap widened in 1H26. Consumption grew 5.3%, another 117 GW of renewables was connected (38.6 GW wind, 72.1 GW solar), and wind hours fell 170 to 917.")
P("Longyuan's fleet has stayed slightly above the national average (73 hours in 2025, 65 hours in 1H26), which reflects good sites and maintenance. It cannot escape the trend, because the same grid constraints and spot prices apply to everyone in a province. The company expects more than 200 GW a year of new wind and solar during the 15th Five-Year Plan (2026-30), so we see no quick end to the supply overhang.")
CH("chart_05_wind_hours_vs_industry.png", "Figure 5: Longyuan's wind hours track the national decline, with a steady 60-75 hour advantage")
H2("Document 136 and the move to market pricing")
P("The NDRC and NEA issued the Notice on Deepening the Marketisation Reform of Renewable Energy Grid-connected Electricity Prices (Document No. 136) in January 2025, with 1 June 2025 as the dividing line. Projects connected before that date keep a guaranteed volume at a mechanism price no higher than the local coal benchmark. Projects connected after it bid for a mechanism price and volume in provincial auctions, with the volume sized to each province's renewable consumption target. In both cases the generator sells into the market and receives or pays the difference between the average market price and its mechanism price, so for the covered volume it works like a contract for difference. Output above the mechanism volume earns the market price. Green certificate income cannot be counted twice, and storage can no longer be made a condition of grid connection.")
P("For Longyuan this has three effects. The first is that realised prices on new projects are set by auction and tend to fall, especially for solar, where midday prices collapse when everyone is generating. The second is that a larger share of output is exposed to provincial spot markets, which adds volatility. The third is that the guaranteed volume protects the existing fleet in the near term. Management responded with trading-support systems in seven provinces and a centralised green-certificate sales team. In 2025 the company traded 16.3m green certificates (up 59%) and 8.56 TWh of green power contracts (up 28%), including its first six-year green power contract, in Fujian, priced more than RMB20/MWh above comparable contracts signed in the same period.")
H2("Subsidies, VAT and other policy changes")
P("Older wind and solar projects receive a renewable tariff premium paid from a national fund. Since 2020 each project must be approved onto a subsidy list before payment, and the fund has run behind. Longyuan's trade receivables, mostly this tariff premium, were RMB44.0bn at end-2025 and RMB46.9bn at 30 June 2026, about 1.5 times annual revenue. The directors consider the credit risk remote because the government funds the premium, and the balance carries no due date. Each project's subsidy also stops once it reaches its full-lifecycle reasonable utilisation hours, so the oldest farms lose part of their tariff as they age.")
P("In 2026 the company also lost most of the VAT refund it received under the collect-and-refund scheme. Other net income fell to RMB292m in 1H26 from RMB640m, which the interim report attributes to the policy change. We model RMB520m of other net income in FY26E and RMB450m a year after that.")
P("Some policy changes help. In April 2026 the central government added total carbon emissions, the non-fossil share of energy use and the clean-power share of new consumption to the performance evaluation of local governments. In June 2026 four ministries issued rules that set minimum renewable consumption targets for each region and for large energy users. The 15th Five-Year Plan for the new energy system, also issued in June 2026, aims to have a clean, low-carbon system largely in place by 2030. These measures support demand for green power and certificates. They do not fix the near-term surplus of capacity.")
PB()

# =====================================================================
# OPERATIONS
# =====================================================================
H1("Operations")
H2("Capacity, generation and hours")
ops_rows = [
    ["Wind capacity, year end (MW)"] + [f0(g("Operations.wcap", y)) for y in Y[:4]],
    ["Solar capacity, year end (MW)"] + [f0(g("Operations.scap", y)) for y in Y[:4]],
    ["Coal capacity (MW)"] + [f0(g("Operations.ccap", y)) for y in Y[:4]],
    ["Total consolidated capacity (MW)"] + [f0(g("Operations.tcap", y)) for y in Y[:4]],
    ["Wind generation (GWh)"] + [f0(g("Operations.wgen", y)) for y in Y[:4]],
    ["Solar generation (GWh)"] + [f0(g("Operations.sgen", y)) for y in Y[:4]],
    ["Wind hours, reported"] + [f0(g("Operations.whrs_rep", y)) for y in Y[:3]] + ["n.a."],
    ["Wind hours, model basis (generation / average capacity)", "n.a."] + [f0(g("Operations.whrs", y)) for y in Y[1:4]],
    ["Solar hours, model basis", "n.a."] + [f0(g("Operations.shrs", y)) for y in Y[1:4]],
    ["Wind revenue per MWh generated (RMB, ex-VAT)"] + [f1(g("Operations.wpx", y)) for y in Y[:4]],
    ["Solar revenue per MWh generated (RMB, ex-VAT)"] + [f1(g("Operations.spx", y)) for y in Y[:4]],
    ["Wind on-grid tariff, reported (RMB/MWh, ex-VAT)", "455", "466", "420", "n.a."],
]
TB("Operating data", ["", "2023A", "2024A", "2025A", "2026E"], ops_rows, [46, 13, 13, 13, 13],
   "Company annual reports and results announcements; our estimates. 2023 generation derived from the 2024 y/y changes. Reported tariff for 2025 converted from RMB475 including 13% VAT.")
P("Our forecasts use generation hours on average consolidated capacity, because that ties directly to reported generation. The company's reported utilisation hours are time-weighted for capacity added during the year and run about 35 hours higher in 2025. On our basis wind ran 2,017 hours in 2025 and we forecast 1,915 for 2026E, consistent with nine-month hours of 1,379 (minus 132 y/y) and a stronger fourth quarter.")
CH("chart_04_generation_mix.png", "Figure 6: Generation growth now comes from solar and new capacity while wind output per MW falls")
H2("Where the wind is weak")
P("Longyuan reports generation and capacity by province but not revenue, so generation is the best guide to geographic exposure. The decline in 2026 is concentrated in northern and coastal provinces with heavy curtailment or weaker wind: Inner Mongolia, Shanxi, Shandong, Hebei and the Jiangsu offshore fleet. New capacity lifted Xinjiang, Qinghai and Hainan, where wind capacity rose from 99 MW to 537 MW in the year to September.")
prov = [("Inner Mongolia", 3178.30, 4165.465, -15.93), ("Jiangsu (offshore)", 2191.60, 3536.064, -12.28), ("Gansu", 2669.30, 3466.657, 0.02),
        ("Xinjiang", 2521.50, 3212.618, 15.77), ("Guangxi", 2317.85, 2685.495, -8.10), ("Yunnan", 1440.30, 2420.983, 1.42), ("Liaoning", 1639.70, 2360.525, 10.06),
        ("Hebei", 1851.35, 2360.441, -10.51), ("Fujian", 1053.10, 2113.707, -3.77), ("Heilongjiang", 1761.15, 1967.298, -5.11), ("Shanxi", 1336.95, 1589.744, -25.60),
        ("Jiangsu (onshore)", 1338.50, 1488.693, -11.09), ("Ningxia", 1339.35, 1407.310, -1.88), ("Shandong", 696.40, 850.196, -24.19), ("Qinghai", 650.00, 768.176, 68.30), ("Hainan", 537.00, 277.822, 215.23)]
TB("Wind generation by province, nine months to September 2026 (largest provinces and biggest movers)", ["Province", "Wind capacity Sep-26 (MW)", "9M26 generation (GWh)", "y/y"],
   [[a, f0(b), f0(c), f"{d:+.1f}%"] for a, b, c, d in prov] + [["Total wind (all regions)", "33,050", "43,894", "-5.0%"]],
   [36, 22, 22, 14], "HKEX announcement of 9M26 results (29-Oct-2026).", bold_rows=[len(prov)])
H2("Prices")
P("Wind revenue per MWh generated (segment revenue, including green certificates and other income, divided by generation) rose to RMB475 in 2024 and then fell to RMB412 in 2025 and RMB398 in the first nine months of 2026. The reported on-grid wind tariff including VAT fell from RMB527/MWh in 2024 to 475 in 2025 and 457 in 1H26. The company attributes this to more market sales, more parity projects and mix. Solar has held up better recently, at RMB308/MWh including VAT in 1H26, flat y/y, after falling from RMB335 in 2024 to 318 in 2025.")
CH("chart_06_realised_price.png", "Figure 7: Realised wind prices fell 13% in 2025; we model slower declines from here")
PB()

# =====================================================================
# FINANCIAL ANALYSIS
# =====================================================================
H1("Financial analysis")
H2("Three years of reported results")
P(f"On a continuing-operations basis, with prior years restated for acquisitions from CHN Energy, revenue was RMB29.6bn in 2023, RMB31.5bn in 2024 and RMB30.3bn in 2025. The headline 18.6% revenue decline reported for 2025 compares with a 2024 figure that still included the coal plants. Attributable profit was RMB6.26bn, 6.39bn and 4.64bn. The 2025 decline of 27% came almost entirely from wind: wind segment revenue fell RMB2.8bn (minus 9.6%) as tariffs and hours both dropped, while solar revenue rose RMB1.4bn. Depreciation rose RMB1.3bn with the larger fleet. Impairments fell to RMB89m from RMB1.0bn, which cushioned the result.")
is_hist = [
    ["Revenue", "rev"], ["Other net income", "othinc"], ["Depreciation and amortisation", "da"], ["Personnel costs", "pers"], ["Impairment of non-current assets", "impn"],
    ["Operating profit (EBIT)", "ebit"], ["EBITDA", "ebitda"], ["Net finance expenses", "nfin"], ["Profit before tax", "pbt"], ["Attributable profit", "npa"]]
TB("Reported income statement summary (RMB m)", ["", "2023A", "2024A", "2025A"], [[a] + [f0(g(f"IS.{k}", y)) for y in Y[:3]] for a, k in is_hist] +
   [["EBITDA margin"] + [pc(g("IS.ebitda_m", y)) for y in Y[:3]], ["EPS (RMB, reported)"] + [f3(g("IS.eps", y)) for y in Y[:3]], ["DPS (RMB)"] + [f3(g("IS.dps", y)) for y in Y[:3]]],
   [46, 18, 18, 18], "Company results announcements and annual reports. 2023 and 2024 as restated in the following year's filing; EPS as reported (2023 and 2024 include discontinued coal).", bold_rows=[5, 9])
CH("chart_07_eps_history_forecast.png", "Figure 8: EPS has fallen from RMB0.89 in 2021 to a forecast RMB0.42 in 2026E")
H2("2026 so far")
qr = M["Q.q_rev"]; qn = M["Q.q_npa"]; qe = M["Q.q_ebit"]; qo = M["Q.q_oi"]
TB("Interim results (RMB m, IFRS)", ["", "1H25", "1H26", "9M25", "9M26", "3Q25", "3Q26", "Q4 25", "Q4 26E"],
   [["Revenue"] + [f0(v) for v in qr], ["Other net income"] + [f0(v) for v in qo], ["Operating profit"] + [f0(v) for v in qe], ["Attributable profit"] + [f0(v) for v in qn]],
   [22, 9.75, 9.75, 9.75, 9.75, 9.75, 9.75, 9.75, 9.75], "2026 interim report; 9M26 results announcement (9M25 restated); Q4 = full year less nine months; Q4 26E from our model.")
P(f"Attributable profit fell 28.2% in 1H26 and 58.7% in the third quarter, on IFRS. The A-share report on PRC accounting standards shows RMB2,817m for nine months (minus 36.8%) and RMB442m for the third quarter (minus 57.8%). The two bases differ by about RMB190m over nine months; the dividend is set on the PRC figure. Personnel costs fell 29% in 1H26, which we read as a timing effect in accruals, so we expect some of it to reverse in the fourth quarter.")
CH("chart_08_period_profit.png", "Figure 9: Our FY26E needs a positive fourth quarter after a loss in Q4 2025")
H2("Balance sheet and leverage")
P(f"Total borrowings were RMB151.5bn at end-2025 and RMB153.6bn at 30 June 2026, of which about RMB59bn is due within a year. Cash is small (RMB2.2bn), so the company relies on rolling bank loans, ultra-short-term debentures and loans from CHN Energy group companies. The company-defined net gearing ratio (net debt over net debt plus equity) was 63.3% at end-2025 and 62.9% at mid-2026. On our definition, including leases, net debt was {xx(g('BS.nd_ebitda','2025A'))} EBITDA in 2025. Net current liabilities of RMB24.4bn at mid-2026 reflect that short-term funding structure. CHN Energy's backing and continuous access to the domestic bond market have kept refinancing routine.")
P("Funding costs are falling. Net finance expense was RMB3.45bn in 2025 (about 2.4% of opening borrowings) and RMB2.48bn in the first nine months of 2026, an annualised 2.2%. We use 2.18% for FY26E and 2.05% from 2028E.")
CH("chart_11_leverage.png", "Figure 10: Leverage peaks this year and eases as capex falls")
CH("chart_12_receivables.png", "Figure 11: Receivables, mostly unpaid subsidies, exceed a year of revenue")
H2("Cash flow and dividends")
P(f"Reported operating cash flow was RMB14.3bn, 17.1bn and 21.8bn in 2023-25. Longyuan classifies interest paid (RMB3.3-3.6bn a year) in financing, so reported operating cash flow overstates what is left after the lenders are paid. Capex was RMB23.8bn, 26.9bn and 23.9bn in cash terms, so free cash flow was negative in each year. The gap was funded with debt. In our projections operating cash flow is after interest, and free cash flow turns positive in FY26E.")
P("Dividends per share were RMB0.1171 for FY22, 0.2225 for FY23, 0.2278 for FY24 and 0.1625 for FY25 (an RMB0.10 interim, the company's first, plus an RMB0.0625 final). The 2025-2027 cash dividend plan, approved in March 2025, sets the payout at not less than 30% of attributable profit. In practice the board pays exactly 30% of the PRC GAAP figure: RMB1,358m for FY25 on PRC GAAP profit of RMB4,526m. The board declared no interim dividend for 1H26.")
CH("chart_10_cash_flow.png", "Figure 12: Free cash flow turns positive as capex falls")
CH("chart_13_dps.png", "Figure 13: Dividends track profit at a 30% payout")
PB()

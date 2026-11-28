# Peer data. Sources: company FY2025 results and 1H2026 interim announcements (HKEXnews) unless noted.
# Prices: IBKR snapshot 26-Nov-2026 ~05:25 UTC (intraday HK session; A-shares delayed).
# FX: ECB reference via Frankfurter, 25-Nov-2026: HKD1 = CNY0.85171
HKD_CNY = 0.85171
peers = [
 # name, ticker, group, px, px_ccy, rep_ccy, eps25, eps1h25, eps1h26, dps25, bvps, gearing, gearing_def, src_note
 dict(name="China Longyuan Power (H)", tic="916 HK", grp="Subject", px=5.255, pccy="HKD", rccy="CNY",
      eps25=0.5548, eps1h25=0.4210, eps1h26=0.3023, dps25=0.1625, bvps=76760.413/8359.816, gear=62.9, gdef="ND/(ND+E)", src="AR2025; IR1H26"),
 dict(name="China Longyuan Power (A)", tic="001289 CH", grp="Subject", px=13.54, pccy="CNY", rccy="CNY",
      eps25=0.5548, eps1h25=0.4210, eps1h26=0.3023, dps25=0.1625, bvps=76760.413/8359.816, gear=62.9, gdef="ND/(ND+E)", src="AR2025; IR1H26"),
 dict(name="Datang Renewable", tic="1798 HK", grp="China renewables", px=0.845, pccy="HKD", rccy="CNY",
      eps25=0.1666, eps1h25=0.2046, eps1h26=0.0708, dps25=0.06, bvps=(34183.098-14304.599)/7273.701, gear=64.5, gdef="ND/(ND+E)", src="FY25 results; 1H26 interim"),
 dict(name="Jingneng Clean Energy", tic="579 HK", grp="China renewables", px=1.505, pccy="HKD", rccy="CNY",
      eps25=0.3575, eps1h25=1982.660/8244.508, eps1h26=0.1639, dps25=0.18, bvps=(34767.762-3034.747)/8244.508, gear=54.1, gdef="ND/(ND+E)", src="FY25 results; 1H26 interim; DPS incl. RMB0.0423 special"),
 dict(name="Xinyi Energy", tic="3868 HK", grp="China renewables", px=0.74, pccy="HKD", rccy="CNY",
      eps25=0.1200, eps1h25=0.0537, eps1h26=0.0376, dps25=0.065*HKD_CNY, bvps=13287.662/8519.712, gear=31.0, gdef="ND/(ND+E) from ND/E 44.9%", src="FY25 results; 1H26 interim; DPS HK$0.065"),
 dict(name="Concord New Energy", tic="182 HK", grp="China renewables", px=0.285, pccy="HKD", rccy="CNY",
      eps25=0.0178, eps1h25=0.0358, eps1h26=0.0129, dps25=0.003*HKD_CNY, bvps=1.10, gear=72.3, gdef="Liabilities/assets", src="FY25 results; 1H26 interim"),
 dict(name="Three Gorges Renewables", tic="600905 CH", grp="China renewables", px=3.08, pccy="CNY", rccy="CNY",
      eps25=3714/28620, eps1h25=(1219/(1-0.6805))/28620, eps1h26=1219/28620, dps25=0.041, bvps=None, gear=None, gdef="", src="Sina/Changjiang Sec summaries of FY25 AR and 1H26 report; shares ~28.62bn assumed"),
 dict(name="China Power Intl", tic="2380 HK", grp="Diversified IPPs", px=2.59, pccy="HKD", rccy="CNY",
      eps25=0.24, eps1h25=0.21, eps1h26=0.10, dps25=0.168, bvps=3.29, gear=65.0, gdef="ND/total capital (approx.)", src="FY25 results; 1H26 interim; no 2026 interim dividend"),
 dict(name="China Resources Power", tic="836 HK", grp="Diversified IPPs", px=19.77, pccy="HKD", rccy="HKD",
      eps25=2.80, eps1h25=1.52, eps1h26=1.28, dps25=1.127, bvps=121782.653/(14518.950/2.80), gear=53.6, gdef="ND/(ND+E) from ND/E 115.5%", src="FY25 results; 1H26 interim"),
 dict(name="Huaneng Power (H)", tic="902 HK", grp="Diversified IPPs", px=5.81, pccy="HKD", rccy="CNY",
      eps25=0.75, eps1h25=0.52, eps1h26=0.37, dps25=0.40, bvps=(137979.846-73474.554)/15698.093, gear=65.2, gdef="Liabilities/assets", src="FY25 results; 1H26 interim"),
 dict(name="Huadian Power (H)", tic="1071 HK", grp="Diversified IPPs", px=4.145, pccy="HKD", rccy="CNY",
      eps25=0.49, eps1h25=0.33, eps1h26=0.25, dps25=0.23, bvps=(70759.878-21001.710)/11611.774, gear=None, gdef="", src="FY25 results; 1H26 interim; 2026 interim DPS RMB0.09"),
 dict(name="China Yangtze Power", tic="600900 CH", grp="Defensive yield", px=31.80, pccy="CNY", rccy="CNY",
      eps25=1.3964, eps1h25=0.5336, eps1h26=0.6031, dps25=1.00, bvps=None, gear=None, gdef="", src="FY25 AR (LSE RNS); 1H26 report summary (Sina/Gelonghui)"),
 dict(name="CGN Power (H)", tic="1816 HK", grp="Defensive yield", px=3.33, pccy="HKD", rccy="CNY",
      eps25=0.193, eps1h25=0.118, eps1h26=0.121, dps25=0.086, bvps=(123730.277-52.200)/50498.806, gear=63.7, gdef="ND/(ND+E) from ND/E 175.2%", src="FY25 results; 1H26 interim"),
 dict(name="China National Nuclear Power", tic="601985 CH", grp="Defensive yield", px=9.88, pccy="CNY", rccy="CNY",
      eps25=0.45, eps1h25=None, eps1h26=None, dps25=0.18, bvps=None, gear=None, gdef="", src="Soochow Sec / CNStock summaries of FY25 AR; 1H26 not collected"),
 dict(name="CLP Holdings", tic="2 HK", grp="Defensive yield", px=80.40, pccy="HKD", rccy="HKD",
      eps25=4.14, eps1h25=2.23, eps1h26=2.37, dps25=3.20, bvps=110462/2526.451, gear=34.0, gdef="ND/total capital", src="FY25 results; 1H26 interim"),
 dict(name="Power Assets", tic="6 HK", grp="Defensive yield", px=66.65, pccy="HKD", rccy="HKD",
      eps25=2.93, eps1h25=1.43, eps1h26=None, dps25=2.82, bvps=103130/2134.261, gear=0.0, gdef="Net cash HK$42.5bn", src="FY25 results; 1H26 EPS distorted by UKPN disposal gain"),
 dict(name="Hong Kong and China Gas", tic="3 HK", grp="Defensive yield", px=7.355, pccy="HKD", rccy="HKD",
      eps25=0.305, eps1h25=0.159, eps1h26=0.195, dps25=0.35, bvps=60158.4/(3640.3/0.195), gear=43.0, gdef="ND/(ND+E)", src="FY25 results (20-Mar-2026); 1H26 interim (18-Aug-2026); price = IBKR 26-Nov-2026 close"),
]
def to_px_ccy(v, rccy, pccy):
    if v is None: return None
    if rccy==pccy: return v
    if rccy=="CNY" and pccy=="HKD": return v/HKD_CNY
    if rccy=="HKD" and pccy=="CNY": return v*HKD_CNY
for p in peers:
    f=lambda v: to_px_ccy(v,p['rccy'],p['pccy'])
    p['ltm']= (p['eps25']-p['eps1h25']+p['eps1h26']) if (p['eps1h25'] is not None and p['eps1h26'] is not None) else None
    p['pe25']= p['px']/f(p['eps25']) if p['eps25']>0 else None
    p['pe_ltm']= p['px']/f(p['ltm']) if p['ltm'] and p['ltm']>0 else None
    p['yld']= f(p['dps25'])/p['px']*100
    p['payout']= p['dps25']/p['eps25']*100
    p['h1g']= (p['eps1h26']/p['eps1h25']-1)*100 if (p['eps1h25'] and p['eps1h26'] is not None) else None
    p['pb']= p['px']/f(p['bvps']) if p['bvps'] else None
if __name__=="__main__":
    print(f"{'name':30}{'px':>8}{'PE25':>7}{'PEltm':>7}{'Yld':>6}{'Pay':>6}{'1H g':>7}{'P/B':>6}{'Gear':>6}")
    for p in peers:
        fmt=lambda v,d=1: ('{:.%df}'%d).format(v) if v is not None else '-'
        print(f"{p['name']:30}{p['px']:>8}{fmt(p['pe25']):>7}{fmt(p['pe_ltm']):>7}{fmt(p['yld']):>6}{fmt(p['payout'],0):>6}{fmt(p['h1g']):>7}{fmt(p['pb'],2):>6}{fmt(p['gear'],0):>6}")

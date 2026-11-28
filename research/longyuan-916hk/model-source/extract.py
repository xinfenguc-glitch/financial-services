import json
from openpyxl import load_workbook
MODEL="/home/user/financial-services/research/longyuan-916hk/Longyuan_916HK_Earnings_Model.xlsx"
R=json.load(open("final.rows.json")); wb=load_workbook(MODEL,data_only=True)
Y=["2023A","2024A","2025A","2026E","2027E","2028E","2029E","2030E"]; C="CDEFGHIJ"
M={"years":Y}
for sh,keys in {"Operations":["wcap","scap","ccap","tcap","wgen","sgen","tgen","whrs","shrs","wpx","spx","whrs_rep","solar_mix","tgen_g"],
 "IS":["wrev","srev","orev","rev","rev_g","othinc","da","pers","rm","adm","impn","impf","oox","opex","ebit","ebit_m","ebitda","ebitda_m","finc","fexp","nfin","assoc","pbt","taxx","etr","np","np_d","np_oe","np_nci","npa","npa_g","sh_end","sh_avg","eps","eps_g","npa_prc","div_tot","dps","payout_ifrs","bvps","roe"],
 "BS":["nfa","inv_a","onca","rec","oca","cash","ta","borr","lease","pay","oncl","tl","se","nci","tle","nd","gear","nd_ebitda","rec_rev"],
 "CF":["cf_np","cf_da","cf_imp","cf_wc","cfo","cf_capex","fcf","cf_raise","cf_div","cf_ncidiv","cf_debt","cf_end","div_cover"]}.items():
    for k in keys: M[f"{sh}.{k}"]=[wb[sh][f"{c}{R[k]}"].value for c in C]
for k in ["v_roe27","v_roe28","v_roes","v_coe","v_g","v_pbfair","v_bv27","v_pb_rmb","v_pb_hkd","d_nopat","d_fcff","d_wacc","d_gt","d_pv","d_tv","d_ev","d_tvpct","d_nd","d_nci","d_assoc","d_raise","d_eq","d_sh","d_rmb","d_hkd","d_impl","d_zero","p_pbm","p_bv26","p_pb_hkd","p_pem","p_eps","p_pe_hkd","y_dps","y_req","y_hkd","pt_raw","pt","pt_up","pt_yld","pt_tsr","rating","pt_pb","pt_pe"]:
    M[f"V.{k}"]=wb["Valuation"][f"C{R[k]}"].value
for k in ["d_nopat","d_da","d_capex","d_wc","d_fcff"]:
    M[f"V.{k}_row"]=[wb["Valuation"][f"{c}{R[k]}"].value for c in "CDEF"]
for k in ["ff_pb","ff_dcf","ff_ppb","ff_ppe","ff_yld","ff_52w"]:
    M[f"FF.{k}"]=[wb["Valuation"][f"{c}{R[k]}"].value for c in "BCD"]
for k in ["px_h","px_a","fx","sh_h","sh_a","sh_tot","coe","rf","beta","erp","g_pb","kd","dw","wacc","g_dcf","req_yld","w_pb","w_dcf","w_ppb","w_ppe","wht"]:
    M[f"I.{k}"]=wb["Inputs"][f"C{R[k]}"].value
for k in ["wind_add","solar_add","wind_hrs","solar_hrs","wind_px_g","solar_px_g","capex","oth_inc","imp","d_rec","payout"]:
    for nm in ["base","bull","bear"]:
        M[f"S.{k}_{nm}"]=[wb["Inputs"][f"{c}{R[k+'_'+nm]}"].value for c in "FGHIJ"]
for k in ["oth_rev","pers_g","rm_gw","adm_g","oox_pct","da_rate","fin_rate","assoc_in","tax","nci_pct","prc_ratio","nci_div","raise","cash_tgt"]:
    M[f"A.{k}"]=[wb["Inputs"][f"{c}{R[k]}"].value for c in "FGHIJ"]
wq=wb["Interim"]
for k in ["q_rev","q_oi","q_ebit","q_fin","q_pbt","q_np","q_npa"]:
    M[f"Q.{k}"]=[wq[f"{c}{R[k]}"].value for c in "BCDEFGHI"]
ws=wb["Sensitivity"]
M["SENS.dcf"]=[[ws.cell(row=r,column=c).value for c in range(2,8)] for r in range(4,10)]
M["SENS.pb"]=[[ws.cell(row=r,column=c).value for c in range(2,8)] for r in range(13,19)]
M["SENS.eps"]=[[ws.cell(row=r,column=c).value for c in range(2,8)] for r in range(22,28)]
wc=wb["Comps"]
rows=[]
r=5
while wc.cell(row=r,column=1).value:
    rows.append([wc.cell(row=r,column=c).value for c in range(1,26)]); r+=1
M["COMPS"]=rows
stats=[]
for r in range(r+1,r+16):
    v=[wc.cell(row=r,column=c).value for c in range(1,22)]
    if v[0]: stats.append(v)
M["COMPS_STATS"]=stats
M["SNAP"]=json.load(open("snap.json"))
json.dump(M,open("M.json","w"),indent=0,default=str)
print(len(M), M["V.pt"], M["V.rating"], [round(x,1) for x in M["IS.npa"]])
# consensus
from consensus_data import CONS
M2=json.load(open("M.json"))
wcs=wb["Consensus"]
for k in CONS: M2[f"CONS.{k}"]=CONS[k][2]
for k in ["x_rev","x_ebitda","x_ebit","x_int","x_pbt","x_ni","x_eps","x_dps","x_capex","x_nd","c_chk","c_ndeb"]:
    M2[f"CONS.{k}"]=[wcs[f"{c}{R[k]}"].value for c in "FGHIJ"]
for k in ["q4_rev","q4_rev25","q4_ni_ifrs","q4_ni_prc","q4_ni25","q4_ours","ntm_w","ntm_ceps","ntm_oeps","ntm_cpe","ntm_ope","ntm_cyld","ntm_oyld"]:
    M2[f"CONS.{k}"]=wcs[f"F{R[k]}"].value
json.dump(M2,open("M.json","w"),indent=0,default=str)
print("consensus extracted")

# coal exit
M3=json.load(open("M.json"))
wce=wb["Coal exit"]
for k in ["ce_cap","ce_stake","ce_val","ce_val100","ce_appr","ce_na","ce_np","ce_rev","ce_pb","ce_pe","ce_mw"]:
    M3[f"CE.{k}"]=[wce[f"{c}{R[k]}"].value for c in "CD"]
for k in ["ce_cons","ce_fvret","ce_book","ce_gain","ce_gtax","ce_gnet","ce_cash","ce_debt","ce_lypb"]:
    M3[f"CE.{k}"]=wce[f"C{R[k]}"].value
for k in ["cs_rev","cs_trade","cs_op","g_rev","g_op","cs_np","cs_npa","g_npa","cs_revsh","cs_opsh","cs_npash","cs_ecshare"]:
    M3[f"CE.{k}"]=[wce[f"{c}{R[k]}"].value for c in "CDEFGHI"]
json.dump(M3,open("M.json","w"),indent=0,default=str)
print("coal extracted")

import subprocess, json, sys
from openpyxl import load_workbook
RECALC="/root/.claude/skills/synced/5732a4de-d3e3-4a42-bdca-b0f49fc47308_b4d41d55-38ae-4c9c-ac6b-370050f23a1a/xlsx/scripts/recalc.py"
def build(out, sw, snap=None):
    args=["python3","build_model.py",out,str(sw)]+([snap] if snap else [])
    subprocess.run(args,check=True,capture_output=True)
    r=subprocess.run(["python3",RECALC,out,"90"],capture_output=True,text=True)
    return json.loads(r.stdout)
def read(out):
    R=json.load(open(out+".rows.json")); wb=load_workbook(out,data_only=True)
    g=lambda sh,c,k: wb[sh][f"{c}{R[k]}"].value
    fx=g("Inputs","C","fx"); px=g("Inputs","C","px_h")
    o={"Revenue 2027E":g("IS","G","rev"),"Revenue 2028E":g("IS","H","rev"),"Attributable profit 2026E":g("IS","F","npa"),
       "Attributable profit 2027E":g("IS","G","npa"),"Attributable profit 2028E":g("IS","H","npa"),"EPS 2027E":g("IS","G","eps"),"EPS 2028E":g("IS","H","eps"),
       "DPS 2027E":g("IS","G","dps"),"DPS 2028E":g("IS","H","dps"),"ROE 2028E":g("IS","H","roe"),"Net debt / EBITDA 2028E":g("BS","H","nd_ebitda"),
       "Net gearing 2028E":g("BS","H","gear"),"P/B-ROE value per H share":g("Valuation","C","v_pb_hkd"),"DCF value per H share":g("Valuation","C","d_hkd"),
       "Weighted value per H share":g("Valuation","C","pt_raw"),"Gross yield on 2027E DPS at current price":g("IS","G","dps")/fx/px}
    return o, wb, R
if __name__=="__main__":
    snap={}
    for sw in (1,2,3):
        st=build(f"tmp_s{sw}.xlsx",sw)
        print(sw, st.get("status"), st.get("total_errors"), st.get("error_summary") if st.get("total_errors") else "")
        snap[str(sw)]=read(f"tmp_s{sw}.xlsx")[0]
    json.dump(snap,open("snap.json","w"),indent=1)
    final=sys.argv[1]
    st=build(final,1,"snap.json"); print("final",st.get("status"),st.get("total_errors"),st.get("total_formulas"), st.get("error_summary") if st.get("total_errors") else "")

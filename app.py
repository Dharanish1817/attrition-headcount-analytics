import streamlit as st
import pandas as pd
import plotly.express as px
from analytics import clean,metrics,cohorts
from generate_data import generate
from pathlib import Path
st.set_page_config(page_title="HR Analytics",layout="wide")
st.title("Attrition & Headcount Analytics")
upload=st.file_uploader("Employee CSV",type="csv")
if upload is None:
    st.info("Synthetic demonstration data; not actual employee records.")
    if not Path("employees.csv").exists(): generate()
try:
    df=clean(pd.read_csv(upload if upload else "employees.csv"))
except (ValueError,KeyError,TypeError) as e:
    st.error(str(e));st.stop()
start=st.sidebar.date_input("Start",pd.Timestamp("2023-01-01").date())
end=st.sidebar.date_input("End",pd.Timestamp("2025-01-01").date())
if start>=end: st.error("Choose a valid period");st.stop()
departments=st.sidebar.multiselect("Departments",sorted(df.department.unique()),default=sorted(df.department.unique()))
df=df[df.department.isin(departments)]
m=metrics(df,start,end)
for col,(k,v) in zip(st.columns(4),[(k,m[k]) for k in ["closing","hires","exits","attrition_pct"]]):
    col.metric(k.replace("_"," ").title(), "N/A" if v is None else f"{v:.1f}" if isinstance(v,float) else v)
for col,k in zip(st.columns(3),["time_to_hire","cost_per_hire","span_of_control"]):
    col.metric(k.replace("_"," ").title(),f"{m[k]:.2f}" if pd.notna(m[k]) else "N/A")
seg=pd.DataFrame([{"department":d,**metrics(g,start,end)} for d,g in df.groupby("department")])
if not seg.empty:
    fig=px.bar(seg,x="department",y="attrition_pct")
    fig.add_hline(y=20,line_dash="dash",annotation_text="20% threshold")
    if m["attrition_pct"] is not None: fig.add_hline(y=m["attrition_pct"],annotation_text="Selected overall")
    st.plotly_chart(fig,use_container_width=True)
    st.dataframe(seg)
c=cohorts(df,end)
st.plotly_chart(px.histogram(c,x="tenure_band",color="attrited",barmode="group"),use_container_width=True)
st.plotly_chart(px.histogram(c,x="hire_cohort",title="Hire cohorts"),use_container_width=True)
st.plotly_chart(px.histogram(c.dropna(subset=["separation_cohort"]),x="separation_cohort",title="Separation cohorts"),use_container_width=True)

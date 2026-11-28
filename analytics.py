import pandas as pd

def clean(df):
    df=df.copy()
    df["employee_id"]=pd.to_numeric(df.employee_id,errors="raise").astype(int)
    if df.employee_id.duplicated().any(): raise ValueError("Duplicate employee IDs")
    df["department"]=df.department.fillna("Unknown").str.strip().replace("", "Unknown")
    for c in ["hire_date","separation_date","requisition_date"]:
        df[c]=pd.to_datetime(df[c],errors="raise")
    if df.hire_date.isna().any() or (df.separation_date<df.hire_date).any() or (df.requisition_date>df.hire_date).any(): raise ValueError("Invalid employment dates")
    df["hire_cost"]=pd.to_numeric(df.hire_cost,errors="raise")
    if (df.hire_cost<0).any(): raise ValueError("Negative hiring cost")
    return df

def metrics(df,start,end):
    start,end=pd.Timestamp(start),pd.Timestamp(end)
    if start>=end: raise ValueError("Start must precede end")
    def active(t):
        return (df.hire_date<=t)&(df.separation_date.isna()|(df.separation_date>t))
    opening=active(start).sum()
    closing=active(end).sum()
    exits=df.separation_date.gt(start)&df.separation_date.le(end)
    hires=df.hire_date.gt(start)&df.hire_date.le(end)
    avg=(opening+closing)/2
    hired=df.loc[hires]
    reports=df.loc[active(end)].dropna(subset=["manager_id"]).groupby("manager_id").size()
    return {"opening":int(opening),"closing":int(closing),"hires":int(hires.sum()),"exits":int(exits.sum()),"attrition_pct":float(100*exits.sum()/avg) if avg else None,"time_to_hire":float((hired.hire_date-hired.requisition_date).dt.days.mean()),"cost_per_hire":float(hired.hire_cost.mean()),"span_of_control":float(reports.mean())}

def cohorts(df,end):
    df=df.loc[df.hire_date<=pd.Timestamp(end)].copy()
    stop=df.separation_date.fillna(pd.Timestamp(end)).clip(upper=pd.Timestamp(end))
    df["tenure_band"]=pd.cut((stop-df.hire_date).dt.days/365.25,[-1,1,3,5,float("inf")],labels=["0–1","1–3","3–5","5+"])
    df["hire_cohort"]=df.hire_date.dt.to_period("M").astype(str)
    df["separation_cohort"]=df.separation_date.where(df.separation_date<=pd.Timestamp(end)).dt.to_period("M").astype(str)
    df["attrited"]=df.separation_date.le(pd.Timestamp(end))
    return df

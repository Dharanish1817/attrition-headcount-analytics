import pandas as pd
import pytest
from analytics import clean,metrics,cohorts
from generate_data import generate

def test_metrics(tmp_path):
    p=tmp_path/"employees.csv";generate(p)
    df=clean(pd.read_csv(p))
    m=metrics(df,"2023-01-01","2025-01-01")
    assert len(df)==500
    assert m["opening"]+m["hires"]-m["exits"]==m["closing"]
    assert m["attrition_pct"]>=0

def test_duplicates(tmp_path):
    p=tmp_path/"employees.csv";generate(p)
    df=pd.read_csv(p)
    with pytest.raises(ValueError): clean(pd.concat([df,df]))

def test_cohorts(tmp_path):
    p=tmp_path/"employees.csv";generate(p)
    df=clean(pd.read_csv(p))
    c=cohorts(df,"2025-01-01")
    assert c.tenure_band.notna().all()

def test_invalid_period(tmp_path):
    p=tmp_path/"employees.csv";generate(p)
    df=clean(pd.read_csv(p))
    with pytest.raises(ValueError): metrics(df,"2025-01-01","2025-01-01")

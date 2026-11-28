import random
import csv
from datetime import date,timedelta
def generate(path="employees.csv"):
    rng=random.Random(42)
    rows=[]
    for i in range(500):
        dept=["Engineering","Sales","Operations","HR"][i%4]
        hire=date(2020,1,1)+timedelta(days=rng.randrange(1826))
        leave=hire+timedelta(days=rng.randrange(30,700)) if rng.random()<{"Engineering":.12,"Sales":.25,"Operations":.15,"HR":.10}[dept] else None
        if leave and leave>date(2025,1,1): leave=None
        rows.append(dict(employee_id=i+1,department=dept,hire_date=hire,separation_date=leave or "",requisition_date=hire-timedelta(days=rng.randrange(10,65)),hire_cost=rng.randrange(1000,6000),manager_id="" if i<20 else 1+i%20))
    with open(path,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
if __name__=="__main__": generate()

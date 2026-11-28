# Attrition & Headcount Analytics

Reconstructed HR analytics dashboard using pandas, SQL, Plotly and Streamlit. Includes a deterministic synthetic dataset of 500 employees; original employee records and historical metrics are unavailable.

## Run
```sh
pip install -r requirements.txt
python generate_data.py
streamlit run app.py
python -m pytest -q
```

## Data flow
CSV → type and date validation → period and department filters → KPI calculations → interactive dashboard.

Required CSV columns: employee_id, department, hire_date, separation_date, requisition_date, hire_cost, manager_id. Dates use ISO YYYY-MM-DD; empty separation means active. Blank department is Unknown. Missing cost or requisition dates are excluded from respective averages.

## Metrics
- Headcount: employees active at the selected date.
- Attrition: exits during (start,end] divided by mean opening and closing headcount, times 100. Not annualized.
- Time to hire: mean days from requisition to hire for period hires.
- Cost per hire: mean recorded hiring cost for period hires.
- Span of control: mean active direct reports among manager IDs with at least one active report in the selected population.
- Tenure and hire/separation cohorts are calculated as of end date.

The chart compares department attrition with the selected population average and a 20% threshold. The original 16% figure is not asserted. SQL example uses SQLite and named date parameters. Currency units follow input data.

## Limitations
Synthetic data is not representative of a real employer. Department and manager assignments are static; transfers and rehires are not modeled. Two-point average headcount can distort rates for rapidly changing populations. Tests and UI execution have not yet been verified. Do not upload private HR records to a public repository.

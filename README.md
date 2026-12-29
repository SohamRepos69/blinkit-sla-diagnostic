# blinkit-sla-diagnostic



\# Blinkit Delivery SLA Diagnostic



\## A1. Clean the data



| Check | Rows |

|---|---|

| Raw rows | 20,702 |

| Duplicates removed | 240 |

| Test records removed | 30 |

| Clean rows | 20,432 |

| Cancelled | 660 |

| Delivered | 19,772 |



\- \*\*Duplicates:\*\* if kept, some orders are counted twice and the totals are too high.

\- \*\*Test records:\*\* they all took 1.0 minute, so keeping them makes compliance look better than it is.

\- \*\*City names:\*\* if not fixed, each city splits into several groups and the city results are wrong.



Output of `python clean.py`:



```

Raw rows: 20702

city

Bangalore    3500

Mumbai       3488

mumbai       3457

Mumbai       3439

bengaluru    3415

Bengaluru    3373

test           30

Name: count, dtype: int64

After removing duplicates: 20462

After removing test records: 20432

city

Mumbai       10276

Bengaluru    10156

Name: count, dtype: int64

Duplicates removed: 240

Cancelled: 660

Delivered: 19772

Test records removed: 30

```



\## A2. KPI card



| Field | Value |

|---|---|

| Name | SLA Compliance |

| Definition | Share of delivered orders that arrive within 10 minutes |

| Question Answered | Are we keeping the 10-minute promise? |

| Formula | On-time delivered orders ÷ delivered orders |

| Counted On | 19,772 delivered orders (cancelled orders not included) |

| Cut By | City, cluster, time of day, category, week |

| Target | 90% in every city |

| Starting Point | 84.26% (2 to 29 Nov 2026) |

| Owner | Regional operations director (Assumption) |

| Source | orders\_clean.csv |



Output of `python analysis.py`:



```

Compliance with <= 10: 84.26

Compliance with < 10: 83.38

Orders at exactly 10.0 minutes: 173

```



173 orders sit at exactly 10.0 minutes. I publish the <= 10 version, because the brief says 10 minutes counts as on time. One symbol matters because `<` only counts orders under 10 minutes, so these 173 orders would become late and compliance would drop from 84.26% to 83.38%.


## A3. Baseline in SQL

Queries: `sql/01_overall.sql`, `sql/02_by_city.sql`, `sql/03_by_week.sql`.

Output of `python analysis.py` (A3 part):

```
A3 overall (SQL)
   orders  compliance
0   19772       84.26
A3 by city (SQL)
        city  orders  compliance
0  Bengaluru    9825       84.92
1     Mumbai    9947       83.60
A3 by city (pandas)
city
Bengaluru    84.92
Mumbai       83.60
Name: delivery_minutes, dtype: float64
A3 by week (SQL)
   week  orders  compliance
0     1    4936       86.51
1     2    4960       85.52
2     3    4935       83.73
3     4    4941       81.26
```

- SQL and pandas give the same figures, overall and by city.
- Both cities are below the 90% target.
- Compliance falls every week, from 86.51% in week 1 to 81.26% in week 4, a drop of 5.25 percentage points.

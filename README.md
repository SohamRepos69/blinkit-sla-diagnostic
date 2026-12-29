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

## A4. Stakeholders

| | Low interest | High interest |
|---|---|---|
| **High influence** | **Keep satisfied:** Finance | **Manage closely:** Regional operations director, City operations heads |
| **Low influence** | **Monitor:** Data team | **Keep informed:** Dark-store managers |

Action for each quadrant:

- **Manage closely:** review the results with them every week and agree on the fixes.
- **Keep satisfied:** send a short summary, and involve them when a fix costs money.
- **Keep informed:** send each store its own numbers and ask what is slowing it down.
- **Monitor:** contact them when the data or the dashboard needs a change.

| Ask | Need | Build |
|---|---|---|
| "Find out why fewer orders arrive within 10 minutes" | Know which times, clusters and categories cause the most late orders | A diagnosis of the top 3 bottlenecks and a regional dashboard |

The regional operations director needs to review the top delivery bottlenecks every week so that both cities can get back to the 90% target.

## B1. By time of day

Query: `sql/04_by_daypart.sql`

```
B1 by time of day (SQL)
      day_part  orders  late_orders  compliance
0    1 Morning    3509          274       92.19
1     2 Midday    3253          240       92.62
2  3 Afternoon    3739          268       92.83
3    4 Evening    7387         2197       70.26
4      5 Night    1884          134       92.89
```

Evening (19 to 21) is the only day-part below the 90% target, at 70.26%, while the other four are between 92.19% and 92.89%.


## B2. By dark-store cluster

Query: `sql/05_by_cluster.sql`

```
B2 by cluster (SQL)
        city       cluster  orders  late_orders  compliance  worst_rank
0  Bengaluru    Whitefield    2478          633       74.46           1
1  Bengaluru   Koramangala    2473          289       88.31           2
2  Bengaluru   Indiranagar    2399          276       88.50           3
3  Bengaluru    HSR Layout    2475          284       88.53           4
4     Mumbai   Lower Parel    2534          420       83.43           1
5     Mumbai  Andheri West    2466          404       83.62           2
6     Mumbai         Powai    2460          402       83.66           3
7     Mumbai        Bandra    2487          405       83.72           4
```

Whitefield stands apart at 74.46%, while the Mumbai ranks are not meaningful because all four clusters sit between 83.43% and 83.72%.
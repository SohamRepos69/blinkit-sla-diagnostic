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

## B3. By category

```
B3 by category
category
Fruits & Vegetables          80.07
Ice Cream & Frozen           83.07
Personal Care & Household    84.82
Grocery & Staples            85.56
Dairy & Bakery               85.95
Snacks & Beverages           86.06
Name: on_time, dtype: float64
B3 category by city
city                       Bengaluru  Mumbai
category
Dairy & Bakery                 84.49   87.41
Fruits & Vegetables            85.99   74.34
Grocery & Staples              85.06   86.06
Ice Cream & Frozen             81.89   84.23
Personal Care & Household      84.94   84.69
Snacks & Beverages             85.96   86.17
B3 category by evening
evening                    False  True
category
Dairy & Bakery             93.49  73.25
Fruits & Vegetables        88.77  61.35
Grocery & Staples          93.58  71.68
Ice Cream & Frozen         93.67  72.34
Personal Care & Household  93.49  70.56
Snacks & Beverages         93.96  72.10
```

The Fruits & Vegetables weakness survives in Mumbai (74.34%, against 85.99% in Bengaluru), and it is the lowest category both in and outside the evening. The Ice Cream & Frozen weakness does not survive, because outside the evening it reaches 93.67%, in line with the other categories.


## B4. Top 3 bottleneck patterns

excess late orders = late orders − orders × overall late rate

```
Overall late rate: 15.74
B4 by ['day_part']
           orders  late_orders  compliance  excess_late
day_part
Evening      7387         2197       70.26       1034.0
Night        1884          134       92.89       -162.6
Midday       3253          240       92.62       -272.2
Morning      3509          274       92.19       -278.5
Afternoon    3739          268       92.83       -320.7
B4 by ['cluster']
              orders  late_orders  compliance  excess_late
cluster
Whitefield      2478          633       74.46        242.9
Lower Parel     2534          420       83.43         21.0
Andheri West    2466          404       83.62         15.7
Powai           2460          402       83.66         14.7
Bandra          2487          405       83.72         13.4
Koramangala     2473          289       88.31       -100.4
Indiranagar     2399          276       88.50       -101.7
HSR Layout      2475          284       88.53       -105.7
B4 by ['city', 'category']
                                     orders  late_orders  compliance  excess_late
city      category
Mumbai    Fruits & Vegetables          1968          505       74.34        195.1
Bengaluru Ice Cream & Frozen           1176          213       81.89         27.8
Mumbai    Ice Cream & Frozen           1211          191       84.23          0.3
Bengaluru Dairy & Bakery               1451          225       84.49         -3.5
Mumbai    Personal Care & Household     934          143       84.69         -4.1
Bengaluru Personal Care & Household     943          142       84.94         -6.5
          Grocery & Staples            2704          404       85.06        -21.7
          Snacks & Beverages           1645          231       85.96        -28.0
Mumbai    Snacks & Beverages           1648          228       86.17        -31.5
Bengaluru Fruits & Vegetables          1906          267       85.99        -33.1
Mumbai    Dairy & Bakery               1461          184       87.41        -46.0
          Grocery & Staples            2725          380       86.06        -49.0
```

| Rank | Segment | Orders | Compliance | Excess late orders | Pattern | Why |
|---|---|---|---|---|---|---|
| 1 | Evening (19 to 21) | 7,387 | 70.26% | 1034.0 | Evening orders are late far more often than at any other time | Hypothesis: too many orders at once for the staff and riders available |
| 2 | Whitefield | 2,478 | 74.46% | 242.9 | Whitefield is much slower than the other seven clusters | Hypothesis: customers live farther from the store |
| 3 | Mumbai, Fruits & Vegetables | 1,968 | 74.34% | 195.1 | This category is slow in Mumbai but not in Bengaluru | Hypothesis: picking and weighing takes longer in Mumbai stores |

One order can be in more than one pattern, so the three numbers should not be added together.

## B5. Evidence check

gap = mean minutes (segment) − mean minutes (comparison), with 95% CI = gap ± 1.96 × SE

```
B5 evidence check
Evening vs other day-parts | gap: 2.08 | 95% CI: 2.0 to 2.15
Whitefield vs other clusters | gap: 1.34 | 95% CI: 1.23 to 1.45
Mumbai Fruits & Veg vs other Mumbai categories | gap: 1.33 | 95% CI: 1.2 to 1.45
Ice Cream vs Grocery, all hours | gap: 0.23 | 95% CI: 0.1 to 0.36
Ice Cream vs Grocery, outside Evening | gap: -0.11 | 95% CI: -0.25 to 0.02
```

| Comparison | Includes zero? | Meaning |
|---|---|---|
| Evening vs other day-parts | No | Evening is slower |
| Whitefield vs other clusters | No | Whitefield is slower |
| Mumbai Fruits & Vegetables vs other Mumbai categories | No | This category is slower in Mumbai |
| Ice Cream vs Grocery, all hours | No | Ice Cream looks slightly slower |
| Ice Cream vs Grocery, outside Evening | Yes | No clear difference |

Ice Cream & Frozen is not a bottleneck. It only looks slower across all hours, and the gap disappears outside the evening, so what looks like a category problem is really the evening problem.

## C1 to C3. Dashboard specification

The full answers for C1, C2 and C3 are in `dashboard_spec.md`. All figures there come from the A3, B1, B2, B3 and B4 outputs above.
## D1. First-read prompt

**Task:** Give me a first read of `orders_raw.csv`, a file of delivery orders.

**Context:** One row per order record. Text columns: order_id, customer_id, store_id, city, category, status. Date and time: order_ts. Whole numbers: items, order_value_inr. Decimals: distance_km, delivery_minutes (blank when cancelled). Status is "delivered" or "cancelled". An order is on time when delivery_minutes <= 10. Compliance = on-time delivered orders ÷ delivered orders.

**Constraints:** Use only the listed columns. Compute every number with code. List your assumptions instead of guessing. If a number cannot be computed, say so. Check for duplicates, test records and different spellings before counting. Do not state causes.

**Format:**
1. Rows, columns and date range
2. Column profile: type, blanks, distinct values
3. Quality issues, with row counts
4. Three headline numbers, each with the code used
5. Questions for the data owner
## D2. Audit of the AI draft

```
D2 proof
1 raw rows: 20702 | real orders: 20432
2 raw rows spelled exactly 'Mumbai': 3380 | all Mumbai: 9947
3 columns: ['order_id', 'customer_id', 'store_id', 'city', 'order_ts', 'category', 'items', 'order_value_inr', 'distance_km', 'delivery_minutes', 'status']
4 average minutes: 7.68 | late orders: 3113
5 customers at 1.0 minute: ['test_01'] | fastest real order: 2.6
6 drop in points: 5.25
7 rider columns: []
8 compliance outside Evening: 92.6 | Whitefield orders: 2478
```

Each claim is proved by the line with the same number above. The code is in `analysis.py`, under "D2 proof".

| # | Quoted claim | Correct statement | Proof | Error type |
|---|---|---|---|---|
| 1 | "The file holds 20,702 orders" | It holds 20,702 rows but only 20,432 real orders | `len(raw)` and `len(orders)` | Duplicates and test rows counted |
| 2 | "Mumbai delivered 3,380 orders" | Mumbai delivered 9,947 orders | `raw["city"] == "Mumbai"` gives 3,380, `len(mumbai)` gives 9,947 | Only one spelling counted |
| 3 | "Average customer satisfaction is 4.2 out of 5" | This cannot be computed, because there is no satisfaction column | `list(raw.columns)` | Invented data |
| 4 | "the 10-minute promise is met for almost every order" | 3,113 of 19,772 delivered orders were late, so compliance is 84.26% | `delivered["late"].sum()` | Average used to answer a question about a share |
| 5 | "The fastest delivery took 1.0 minute, a new record" | 1.0 minute is only in the test records. The fastest real order took 2.6 minutes | `delivered["delivery_minutes"].min()` | Test data treated as real |
| 6 | "a 12-point drop" | The drop is 5.25 points, from 86.51% to 81.26% | `weekly.iloc[0] - weekly.iloc[-1]` | Wrong arithmetic |
| 7 | "caused by a shortage of riders" | Cause unknown, because the data has no rider column | `[c for c in raw.columns if "rider" in c]` is empty | Cause claimed without evidence |
| 8 | "Delays are skyrocketing everywhere, so the worst cluster should be closed" | Outside the evening compliance is 92.6%, above the target, so it is not everywhere. Nothing in the data supports closing Whitefield | `delivered.loc[~evening, "on_time"].mean()` | Exaggeration and unsupported advice |

## D3. Reusable pipeline

Output of `python pipeline.py`:

```
Raw rows: 20702
Duplicates removed: 240
Test records removed: 30
Clean rows: 20432
Cancelled: 660
Delivered: 19772
Overall compliance: 84.26
city
Bengaluru    84.92
Mumbai       83.60
Worst cluster: Whitefield 74.46
```

These are the same figures as in A1 and A3. To use a new file, only the `RAW_FILE` line changes.

## E1. Decision memo

To: Regional operations director

### Decision Required

Approve a four-week evening trial with more riders and pre-packed popular items, and a study of whether Whitefield needs another store.

### What We Found

From 2 to 29 November 2026, 84.26% of delivered orders arrived within 10 minutes, against a target of 90%. Compliance fell from 86.51% in week 1 to 81.26% in week 4. Evening (19 to 21) is the main problem. It is the only day-part below the target, and the other four are all above 92%. Whitefield and Mumbai Fruits & Vegetables are the next two patterns. Ice Cream & Frozen looks weak but is not a bottleneck, because outside the evening it is not clearly slower than Grocery & Staples.

### Evidence

| Pattern | Orders | Compliance | Compared with | Excess late orders | Gap in mean minutes (95% CI) |
|---|---|---|---|---|---|
| Evening | 7,387 | 70.26% | Other day-parts: 92.19% to 92.89% | 1034.0 | 2.08 (2.0 to 2.15) |
| Whitefield | 2,478 | 74.46% | Other clusters: 83.43% to 88.53% | 242.9 | 1.34 (1.23 to 1.45) |
| Mumbai Fruits & Vegetables | 1,968 | 74.34% | Same category in Bengaluru: 85.99% | 195.1 | 1.33 (1.2 to 1.45), against other Mumbai categories |

### Recommendation

- **Add** riders between 19:00 and 22:00 in both cities. Owner: city operations heads. Due: 11 January 2027.
- **Pack** the most popular items before 19:00 each day. Owner: dark-store managers. Due: 11 January 2027.
- **Study** whether another store in Whitefield would shorten deliveries enough to justify its cost. Owner: Bengaluru operations head, with finance. Due: 29 January 2027.
- **Test** pre-packed fruits and vegetables in two Mumbai stores. Owner: Mumbai operations head. Due: 18 January 2027.

### Next Steps

Check evening compliance every week during the trial and compare it with 70.26%. Decide on 8 February 2027 whether to continue. Start collecting rider numbers and packing times for each order.

### Limitations

The data is synthetic and covers only four weeks. It shows where and when orders are late, not why, so the cause is unknown. It has no rider, weather or staffing columns. The actions above are based on hypotheses, which is why they start as trials. One order can be in more than one pattern, so the excess late orders should not be added together.

## E2. Explainer for a dark-store manager

**What does "84% compliance" mean?** Out of every 100 orders we delivered, about 84 reached the customer within 10 minutes and about 16 did not. Our target is 90 out of 100.

**The average delivery takes under 8 minutes, so why is there a problem?** An average mixes fast and slow orders together. Take two orders: one takes 3 minutes and one takes 13. The average is 8 minutes, which looks fine, but one customer still waited too long. Our average is 7.68 minutes, and 3,113 orders were still late. So we count late orders, not only the average.

**What does a 95% interval tell you?** We only looked at four weeks, so our numbers are a good estimate, not perfect. The interval is the range where the true number probably is. Evening orders take about 2.08 minutes longer, and the interval is 2.0 to 2.15 minutes. The whole range is above zero, so evenings really are slower. If a range includes zero, there may be no real difference.

## E3. Extension X1: distance

Query: `sql/06_by_distance.sql`. The columns ending in `no_wf` leave out Whitefield, the weakest cluster.

```
E3 by distance (SQL)
          distance  orders  compliance  orders_no_wf  compliance_no_wf
0   1 Under 1.0 km   10339       91.04         10023             91.08
1  2 1.0 to 1.5 km    5545       82.02          4822             81.56
2    3 Over 1.5 km    3888       69.39          2449             71.54
Whitefield share of orders over 1.5 km: 37.01
```

- Compliance falls as distance grows, from 91.04% under 1 km to 69.39% over 1.5 km. Only the group under 1 km meets the 90% target.
- Without Whitefield the same pattern remains, from 91.08% to 71.54%.
- **Conclusion:** distance is a bottleneck in its own right, not only a Whitefield effect.
- Whitefield is one of 8 clusters but has 37.01% of the orders over 1.5 km. Hypothesis: long distances are a large part of why it is slow.
- This supports studying a closer store, but it does not prove that a new store would be worth its cost.


## E4. AI-use log

The full log and validation note are in `docs/AI_LOG.md`.

## E5. Run order

```
pip install pandas
python make_data.py
python clean.py
python pipeline.py
python analysis.py
```

`make_data.py` is the supplied script. `clean.py` writes `orders_clean.csv`, which `analysis.py` needs. The SQL files in `sql/` are run by `analysis.py`.
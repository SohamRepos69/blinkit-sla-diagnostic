\# Dashboard specification: Delivery SLA



Data source: `orders\_clean.csv`, delivered orders only.

On Time % = orders with delivery\_minutes <= 10 ÷ delivered orders. Target = 90%.



\## C1. Five worksheets



| Worksheet | Question answered | Chart type | Columns shelf | Rows shelf | Marks (colour) | Filters | Values shown |

|---|---|---|---|---|---|---|---|

| 1. Compliance now | Are we meeting the 90% target? | Big number | None | None | Text: On Time %, red because it is below 90% | Status = delivered, City | 84.26% against a 90% target |

| 2. By week | Is compliance rising or falling? | Line with a 90% reference line | Week (1 to 4) | On Time % | Line, one dark blue colour | Status = delivered, City | 86.51%, 85.52%, 83.73%, 81.26% |

| 3. By day-part | When are orders late? | Bar | Day-part | On Time % | Bar, red below 90%, green at or above | Status = delivered, City | Morning 92.19%, Midday 92.62%, Afternoon 92.83%, Evening 70.26%, Night 92.89% |

| 4. By cluster | Which clusters are late most often? | Horizontal bar | On Time % | Cluster, sorted by excess late orders | Bar, green at or above 90%, red below (all 8 are red now) | Status = delivered, City, Top N | Whitefield 74.46%, Lower Parel 83.43%, Andheri West 83.62%, Powai 83.66%, Bandra 83.72%, Koramangala 88.31%, Indiranagar 88.50%, HSR Layout 88.53% |

| 5. By category | Which categories are late most often? | Horizontal bar | On Time % | Category, sorted worst first | Bar, red below 90%, green at or above | Status = delivered, City | Fruits \& Vegetables 80.07%, Ice Cream \& Frozen 83.07%, Personal Care \& Household 84.82%, Grocery \& Staples 85.56%, Dairy \& Bakery 85.95%, Snacks \& Beverages 86.06% |



\## C2. Interactivity



\*\*City filter:\*\* All, Mumbai or Bengaluru. It applies to all five worksheets.



\*\*Top N parameter:\*\* integer, current value 5, range 3 to 8. It limits the cluster chart to the top N clusters by excess late orders. At 5 it shows Whitefield, Lower Parel, Andheri West, Powai and Bandra. The City filter runs first, so with one city selected there are only 4 clusters to show.



\*\*Annotations:\*\*



| Type | Placed on | Exact text | Values it refers to |

|---|---|---|---|

| Mark | Evening bar, day-part chart | "Evening: 70.26%, the only day-part below the 90% target" | Evening 70.26% |

| Point | Week 4 on the line chart | "Week 4: 81.26%, down 5.25 points from week 1" | 86.51% and 81.26% |

| Area | The four Mumbai bars, cluster chart | "Mumbai clusters are all between 83.43% and 83.72%, so their order means little" | 83.43% to 83.72% |



\## C3. Layout and refresh



Canvas: 1200 × 768.



| Order | Component | Size (width × height) |

|---|---|---|

| 1 | Title, City filter and Top N control | 1200 × 68 |

| 2 | Compliance now | 300 × 340 |

| 3 | By week | 900 × 340 |

| 4 | By day-part | 400 × 360 |

| 5 | By cluster | 400 × 360 |

| 6 | By category | 400 × 360 |



Reason for the order: people read from the top left, so they see the result first, then the trend, then where the problem is.



\*\*Refresh:\*\* once a day, early in the morning. Real-time refresh would cost more, because the data connection and computing would run all day, and the regional heads make these decisions daily or weekly, not every minute.


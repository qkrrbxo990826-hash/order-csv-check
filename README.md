# Order CSV Check

A dependency-free Python CLI for checking standardized e-commerce CSV exports locally, without sending your data to a server.

## Quick start

Save this synthetic example as orders.csv:

```csv
order_id,line_id,currency,amount
DEMO-01,1,KRW,12000
DEMO-01,2,KRW,-3000
DEMO-02,1,USD,10.25
```

Run `python3 check_orders.py orders.csv`. The report lists issue codes and one-based data record numbers, never field values. Exit codes: 0 clean, 1 row issues, 2 invalid input. Supports UTF-8 CSV; checks headers, row width, missing IDs, duplicate order lines, currency format, and decimal syntax. Negative amounts are allowed. It does not reconcile settlements or validate currency codes against the ISO list.

## Contributing

Report reproducible cases with synthetic examples only. Do not post real orders or credentials. This is an initial prototype. Header aliases for more export formats would be a useful next step. Licensed under MIT.

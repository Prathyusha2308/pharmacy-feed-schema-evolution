# Pharmacy Feed Schema Evolution

Normalize synthetic pharmacy inventory deliveries from two source schema versions, preserving source rows for rejected records and avoiding patient data.

## Run

Use Python 3.12+ and SQLite 3.39+ (included with most Python 3.12 distributions). Run `python demo.py` inside this folder. The script checks its output before printing it. See [example output](example-output.txt). All data is synthetic.

## Verified sample results

| Input | Result |
|---|---|
| Version 1 with `drug_code=RX1` and `quantity=8` | `item=RX1`, `units=8` |
| Version 2 with `product_id=RX2` and `units=5` | `item=RX2`, `units=5` |
| Version 3 | Quarantined because the schema version is unsupported. |
| Version 2 with `units=-1` | Quarantined because units must be nonnegative. |

## Scope

This local demo illustrates the transformation and its edge cases. Cloud deployment and orchestration are outside this demo.

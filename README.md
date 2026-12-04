# Claims Eligibility As-of Join

Enrich synthetic healthcare claims with the coverage plan effective on the service date. Use half-open intervals and quarantine ambiguous matches.

## Run

Use Python 3.12+ and SQLite 3.39+ (included with most Python 3.12 distributions). Run `python demo.py` inside this folder. The script checks its output before printing it. See [example output](example-output.txt). All data is synthetic.

## Verified sample results

Coverage starts on the start date and ends immediately before the end date. A blank end date means coverage is open-ended.

| Claim | Result | Why |
|---|---|---|
| C1 | Eligible on the new plan | The old plan ends February 1 and the new plan starts February 1, the service date. |
| C2 | Unmatched | No coverage matches the service date. |
| C3 | Ambiguous | Two coverage records are active on the service date, so no plan is assigned. |

![On February 1 the old plan ends, the new plan starts, and claim C1 matches the new plan.](docs/sample-coverage-timeline.png)

Timeline uses the synthetic records from the SQLite demo. The open circle marks an excluded end date. The arrow marks open-ended coverage.

## Scope

This local demo illustrates the transformation and its edge cases. Cloud deployment and orchestration are outside this demo.

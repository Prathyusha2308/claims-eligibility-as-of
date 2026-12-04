# Claims Eligibility As-of Join

Enrich synthetic healthcare claims with the coverage plan effective on the service date. Use half-open intervals and quarantine ambiguous matches.

## Run

Use Python 3.12+ and SQLite 3.39+ (included with most Python 3.12 distributions). Run `python demo.py` inside this folder. The script checks its output before printing it. See [example output](example-output.txt). All data is synthetic.

## Scope

This local demo illustrates the transformation and its edge cases. Cloud deployment and orchestration are outside this demo.

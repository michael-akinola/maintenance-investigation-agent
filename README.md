# Maintenance Investigation Agent

Given a work order, which earlier records should a maintenance planner review?

This first release is a deterministic Python baseline for a future tool-using agent. It retrieves evidence and suggests a human review step. It has no LLM dependency and cannot issue work orders.

## Run locally

Extract the archive, open this folder in VS Code and run in the terminal with Python 3.12. Only the standard library is required.

```powershell
python investigate.py 2802027 --days 30
python -m unittest discover -s tests -v
```

Order 2802027 (21 October 2026) has two earlier Clear Blockage matches on asset REC-B058-ZN01-BLG0984. Review 2801599 (19 October) and 2800490 (13 October). Check whether the requests concern the same fixture and whether the previous work was completed. Matching task labels alone cannot establish a repeat failure or its cause.

## Evidence and limitations

Source: [NYC Parks, AMPS Work Orders, NYC Open Data](https://data.cityofnewyork.us/d/8sdw-8vja) · [Terms](https://opendata.cityofnewyork.us/overview/#termsofuse)

The included snapshot contains the latest 100 labeled orders for one asset through 21 October 2026. Run `python refresh.py` to replace it from the public API. The exact query is in refresh.py. The city can revise historical data. Review the Git diff before committing a refresh.

The tool matches asset ID (evt_object) and trimmed, case-insensitive task label (evt_standwork). It compares calendar dates (evt_date), includes the lower boundary and excludes same-day and later orders. Each reference is an evt_code. Earlier history may be truncated. Unlabeled tasks and different descriptions can hide related work. The snapshot excludes free-text notes and personal contact fields.

## Next milestone

Add read-only retrieval of individual order details. Build reviewed cases with expected citations and explicit unknowns. Compare an agent that chooses retrieval tools against this baseline on citation accuracy, missed records and unsupported conclusions.

## Start version control after ZIP extraction

The ZIP contains source files only. In the extracted folder run:

```powershell
git init -b main
git add .
git commit -m "Initialize maintenance investigation baseline"
```

Create an empty GitHub repository without a README, license or gitignore, then connect and push:

```powershell
git remote add origin https://github.com/michael-akinola/maintenance-investigation-agent.git
git push -u origin main
```

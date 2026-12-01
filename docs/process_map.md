# PM process: current vs future state

## Current state (typical manual process)
```mermaid
flowchart LR
  A[PM due dates in spreadsheet] --> B[Planner checks sheet weekly]
  B --> C[Emails technicians]
  C --> D[Technician does work, tells planner]
  D --> E[Planner updates sheet by hand]
  E --> F[Monthly report built manually in Excel]
```
Pain points: overdue work found late (weekly check); status depends on someone remembering to update the sheet; reports take hours and are already out of date.

## Future state (this project)
```mermaid
flowchart LR
  A[(SharePoint list: PM work orders)] --> B[Power Apps: technician opens task, marks complete]
  B --> A
  A --> C[Power Automate: 07:00 overdue email to planner]
  A --> D[Power BI: compliance, backlog, outages - refresh on demand]
```
What changes: one source of truth; technicians close work where it happens; the planner is told about overdue work every morning; the compliance report is a refresh, not a rebuild.

## Measures of success
| Measure | Baseline (sample data) | Target |
|---|---|---|
| PM compliance (done within 3 days of due) | 75.3% | 90% |
| Overdue PM work orders | 32 | under 10 |
| Time to produce monthly PM report | manual | refresh in under 1 minute |

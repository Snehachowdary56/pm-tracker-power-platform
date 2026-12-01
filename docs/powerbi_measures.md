# Power BI measures (DAX)

Source: SharePoint Online List connector (live list, renamed `pm_work_orders`) plus an `outages` table.
Dates come from the list as text, so measures use DATEVALUE.

```DAX
PM Compliance Rate =
VAR done = FILTER(pm_work_orders, pm_work_orders[Status] = "Completed")
RETURN DIVIDE(
    COUNTROWS(FILTER(done, DATEVALUE(pm_work_orders[CompletedDate]) <= DATEVALUE(pm_work_orders[DueDate]) + 3)),
    COUNTROWS(done))

Overdue PMs =
COUNTROWS(FILTER(pm_work_orders, pm_work_orders[Status] = "Open" && DATEVALUE(pm_work_orders[DueDate]) < TODAY()))

Completed PMs = COUNTROWS(FILTER(pm_work_orders, pm_work_orders[Status] = "Completed"))
```

Visuals: 2 cards (compliance 75.28%, overdue 32), bar chart of overdue PMs by station, stacked column of outage hours
by station and type (planned vs forced), criticality slicer.

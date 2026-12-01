# Power Automate flow: "PM Overdue Daily Alert"

Scheduled cloud flow, every day at 07:00 Atlantic Time (Canada).

1. **Recurrence** – interval 1 day, hour 7, minute 0, time zone Atlantic.
2. **SharePoint – Get items** from `PM_Work_Orders_for_SharePoint`
   - Filter query: `field_10 eq 'Open' and field_8 lt '@{formatDateTime(convertFromUtc(utcNow(),'Atlantic Standard Time'),'yyyy-MM-dd')}'`
     (`field_10` = Status, `field_8` = DueDate; internal names created by the CSV import)
   - Order by `field_8 asc`, top 500.
3. **Select** – Work order, Station, Asset, Due date, Days overdue = `div(sub(ticks(utcNow()), ticks(item()?['field_8'])), 864000000000)`.
4. **Create HTML table** from the Select output.
5. **Office 365 Outlook – Send an email (V2)**
   - Subject: `concat('PM overdue alert: ', length(body('Select')), ' work orders past due')`
   - Body: short instruction plus the HTML table.

Tested 2026-12-01: run succeeded in 2 s; email "PM overdue alert: 32 work orders past due" received.

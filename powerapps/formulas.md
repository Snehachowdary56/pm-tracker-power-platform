# Power Apps (canvas app "PM Tracker") – formulas

Built from the SharePoint list `PM_Work_Orders_for_SharePoint` (Create → SharePoint → list). Data row limit raised from 500 to 2000 so all 914 rows load.

| Control.Property | Formula |
|---|---|
| `TableNameLabel1.Text` | `"PM Tracker - Generating Stations"` |
| `RecordsGallery1.Items` | `Sort(Search([@PM_Work_Orders_for_SharePoint], SearchInput1.Text, Title, Station, AssetName), Status, SortOrder.Descending)` — open work orders first; search by work order, station or asset |
| `RecordsGallery1.TemplateFill` | `If(ThisItem.Status <> "Completed" && DateValue(ThisItem.DueDate) < Today(), RGBA(255, 220, 220, 1), RGBA(0, 0, 0, 0))` — overdue rows in red |
| `Button1.Text` | `"Mark complete"` |
| `Button1.OnSelect` | `Patch(PM_Work_Orders_for_SharePoint, RecordsGallery1.Selected, {Status: "Completed", CompletedDate: Text(Today(), "yyyy-mm-dd")}); Notify("Work order " & RecordsGallery1.Selected.Title & " marked complete", NotificationType.Success)` |
| `Button1.DisplayMode` | `If(IsBlank(RecordsGallery1.Selected) \|\| RecordsGallery1.Selected.Status = "Completed", DisplayMode.Disabled, DisplayMode.Edit)` |

Tested: marked overdue WO00025 (boiler feed pump, Tufts Cove) complete; status and date updated in SharePoint and the button disabled.

Known limit: `Search` over several columns is not delegable to SharePoint, so the app reads up to 2,000 rows and searches on the device. Fine for this list size; a larger list would need `StartsWith` filters or Dataverse.

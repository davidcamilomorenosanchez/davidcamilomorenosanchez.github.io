# Medidas DAX / DAX measures

Tabla: `ai_projects` (importar `ai_projects.csv`, UTF-8). Cambia `date_initiated` y `date_implemented` a tipo Fecha.

```DAX
Total Projects = COUNTROWS(ai_projects)

Projects In Operation = CALCULATE([Total Projects], ai_projects[stage] = "4 Operation")

Delivery Rate % = DIVIDE([Projects In Operation], [Total Projects])

Active Pipeline =
CALCULATE([Total Projects], ai_projects[stage] IN {"1 Planning","2 Development","3 Implementation"})

Retired Projects = CALCULATE([Total Projects], ai_projects[stage] = "5 Retired")

Retired % = DIVIDE([Retired Projects], [Total Projects])

Risk Exposed Projects =
CALCULATE([Total Projects], ai_projects[impact] IN {"Rights-impacting","Safety-impacting","Rights & Safety"})

Risk Exposure % = DIVIDE([Risk Exposed Projects], [Total Projects])

Median Cycle Time (months) = MEDIAN(ai_projects[lead_time_months])

Projects With Valid Cycle Time = CALCULATE([Total Projects], NOT ISBLANK(ai_projects[lead_time_months]))

Contracted % =
DIVIDE(
    CALCULATE([Total Projects], ai_projects[sourcing] = "Contracted"),
    CALCULATE([Total Projects], ai_projects[sourcing] <> "Unknown")
)

Started In Year = CALCULATE([Total Projects], USERELATIONSHIP(DimDate[Date], ai_projects[date_initiated]))
```

Tabla de calendario / Date table (relación activa con `date_initiated`, inactiva con `date_implemented`):

```DAX
DimDate = CALENDAR(DATE(2015,1,1), DATE(2025,12,31))
```

# Guía para construir el dashboard en Power BI Desktop / Build guide

1. **Obtener datos → Texto/CSV** → `ai_projects.csv` (origen UTF-8). *Transformar*: fechas a tipo Fecha, `lead_time_months` a número decimal.
2. Crea la tabla `DimDate` y las relaciones (ver `DAX_measures.md`).
3. Crea las medidas de `DAX_measures.md`.
4. **Página 1 – Resumen de portafolio**
   - Tarjetas: Total Projects, Delivery Rate %, Active Pipeline, Median Cycle Time (months), Risk Exposure %, Retired %.
   - Columnas: `stage` (eje) × Total Projects (embudo del portafolio).
   - Columnas + línea: año (`DimDate[Year]`) con Started In Year y los implementados.
   - Barras apiladas: `agency_abbr` (Top N = 12) × Total Projects, leyenda `stage`.
   - Barras: `topic` × Total Projects; barras: `topic` × Median Cycle Time.
   - Anillos: `impact` y `sourcing`.
   - Segmentadores: `agency`, `topic`, `stage`, `impact`, año.
5. **Página 2 – Detalle**: tabla con `use_case`, `agency_abbr`, `topic`, `stage`, `date_initiated`.
6. Paleta: azules (#1F3864, #3F7CC4, #8FB7E3) y ámbar (#D98E04) para tiempos.
7. **Publicar**: Inicio → Publicar (requiere cuenta de Power BI). Para insertarlo en una web: *Archivo → Insertar informe → Publicar en la web (público)*; úsalo solo con datos públicos, como estos.

Fuente de datos: 2024 Federal AI Use Case Inventory (OMB), datos públicos.

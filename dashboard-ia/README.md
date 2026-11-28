# Dashboard PMO: portafolio de proyectos de IA del gobierno de EE. UU.

**Demo en vivo:** https://davidcamilomorenosanchez.github.io/dashboard-ia/

Dashboard interactivo (ES/EN) que trata cada caso de uso de IA del *2024 Federal AI Use Case Inventory* (OMB, datos públicos) como un proyecto de un portafolio y calcula KPIs de PMO: tasa de entrega, pipeline activo, tiempo de ciclo mediano, exposición a riesgo, proyectos retirados, modelo de ejecución.

Interactive bilingual dashboard that treats each use case of the public 2024 Federal AI Use Case Inventory as a project in a portfolio and computes PMO KPIs.

## Contenido / Contents
- `index.html` + `chart.umd.js` – dashboard web (Chart.js, sin servidores externos).
- `data/ai_projects.csv` – datos limpios (1.757 proyectos).
- `clean.py` – limpieza y normalización (etapas agrupadas, áreas unificadas, fechas inválidas excluidas).
- `powerbi/` – CSV, medidas DAX y guía para armarlo en Power BI Desktop.

## Notas de calidad de datos
Datos autodeclarados por las agencias; el tiempo de ciclo usa solo proyectos con fechas de inicio e implementación válidas (534 de 1.757). Dashboard no oficial.

Autor: David Camilo Moreno Sánchez · https://davidcamilomorenosanchez.github.io/

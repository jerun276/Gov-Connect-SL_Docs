# Administrative Structure & Geo-Analytics

## Administrative Hierarchy (Sri Lanka)

The platform follows the government administrative hierarchy for both complaint routing and role-based visibility:

- **Grama Niladhari (GN) Division**
- **Divisional Secretariat (DS) Division**
- **District Secretariat**
- **Provincial Council**
- **Central Government Level**

## Jurisdiction & Role-Based Visibility

Each role can access map dashboards and analytics limited to their jurisdiction, while higher levels can view aggregated data across larger regions.

- **GN/GS-level users**
  - See complaints and hotspots within their assigned GN/GS area
  - Identify which sub-areas have higher complaint volume and which categories are frequent

- **DS-level users**
  - See complaints and hotspots across all GN/GS areas under the DS division
  - Compare which GN/GS sections have higher issues and longer resolution times

- **District-level users**
  - See roll-ups across DS divisions in the district
  - Compare DS performance, categories, and hotspot clusters

- **Provincial-level users**
  - See roll-ups across districts in the province

- **Central government level**
  - Nationwide visibility
  - Identify which parts of Sri Lanka have the most issues by category, severity, and resolution time

## Map Dashboards (Core Requirements)

- Role-based map view with boundaries for the logged-in user’s jurisdiction
- Heatmap / hotspot visualization for:
  - Complaint volume
  - Priority (Low/Medium/High/Critical)
  - Resolution time / SLA breaches
  - Repeated/duplicate complaints
- Filters:
  - Category, department, date range, priority, status
- Drill-down:
  - Higher roles can drill down from country -> province -> district -> DS -> GN/GS area
- Aggregation:
  - Metrics must be computed at each boundary level (GN, DS, District, Province, National)

## Data Model Notes (Planning)

- Each complaint should have a geo reference:
  - Preferably a point (lat/lng) plus a mapped administrative area (GN, DS, District, Province)
  - If the citizen does not provide location, allow approximate/selected area routing
- Departments/offices should be mapped to administrative areas:
  - A department can be available in one or more districts/divisions
  - Citizen department selection should be filtered by the selected district/division (example: selecting **Jaffna District** shows only departments/offices available in **Jaffna**)
  - Routing should use this mapping to assign the complaint to the correct local office when applicable
- Access control must enforce that users only see:
  - Complaints within their jurisdiction (except higher-authority authorized roles)
  - Aggregated analytics for areas they are permitted to view

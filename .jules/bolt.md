## 2024-05-23 - Date Parsing & API Caching
**Learning:** The dashboard logic was re-fetching data from the API on every filter change, and re-parsing `Date` objects inside loops (O(n*m)).
**Action:** Implemented client-side caching for the dashboard data (`dashboardCache`) and hoisted `Date` parsing outside of filter/calculation loops. Pre-parsing dates upon data receipt further reduced loop overhead.

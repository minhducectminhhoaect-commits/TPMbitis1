## 2024-05-23 - Client-side Caching for Dashboard
**Learning:** The Dashboard was re-fetching the entire dataset from the API every time a filter was applied, causing unnecessary network requests and latency.
**Action:** Implemented a simple client-side cache (`dashboardCache`) and a `force` flag in `loadDashboardData`. Now, filtering operations reuse the locally cached data, eliminating redundant network calls.

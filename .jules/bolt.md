# Bolt's Journal

## 2023-10-27 - Caching Dashboard Data
**Learning:** The `loadDashboardData` function tightly coupled data fetching with filtering/rendering, causing unnecessary API calls on every client-side filter change.
**Action:** Decouple data fetching from data processing. Use a global cache (`dashboardCache`) and split logic into `loadDashboardData` (fetch) and `processDashboardData` (filter/render). Always pre-process dates on fetch to O(N) instead of O(N*K) where K is number of filter actions.

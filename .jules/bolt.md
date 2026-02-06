## 2026-02-06 - Dashboard Caching Pattern
**Learning:** The dashboard was re-fetching data on every filter change, causing unnecessary network latency (N+1-like behavior on UI actions).
**Action:** Implemented a `dashboardCache` with a `force` flag pattern. Fetched data once, parsed dates immediately (O(N) once instead of on every render), and used client-side filtering. Reduced network calls for filtering from 1/action to 0.

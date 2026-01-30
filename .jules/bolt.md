## 2026-01-30 - Client-Side Filtering Reloads Data
**Learning:** The `loadDashboardData` function combined fetching and processing, causing full API re-fetches even for purely client-side operations like date/category filtering.
**Action:** Always separate data fetching from data processing/rendering in dashboard-like views to enable caching and instant filtering.

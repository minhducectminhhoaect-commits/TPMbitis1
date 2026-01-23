## 2024-05-23 - Cache Dashboard Data
**Learning:** The `loadDashboardData` function was fetching the entire dataset from the server on every filter change, causing unnecessary network latency and server load. By separating data fetching from data processing and introducing a client-side cache, we eliminated redundant requests.
**Action:** Always check if data is static or can be cached when implementing filter features on the frontend, especially for expensive operations or large datasets.

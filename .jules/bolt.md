## 2025-01-28 - Separation of Fetch and Process
**Learning:** In `index.html`, `loadDashboardData` combined fetching and processing/filtering in one function. This prevented client-side filtering without re-fetching, causing significant latency on every interaction.
**Action:** Always separate `fetchData` from `processData` in vanilla JS apps to enable easy caching and instant client-side updates.

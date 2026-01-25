## 2026-01-25 - Dashboard Re-fetching Bottleneck
**Learning:** The Dashboard was re-fetching the entire dataset on every client-side filter change, causing unnecessary latency.
**Action:** Implement a client-side cache (`dashboardCache`) and separate fetching from processing logic. Hoist invariant calculations (like `new Date()`) outside of loops to further improve performance.

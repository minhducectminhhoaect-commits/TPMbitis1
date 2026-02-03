## 2024-05-22 - Vanilla JS SPA Caching Strategy
**Learning:** In a lightweight vanilla JS SPA backed by Google Apps Script, treating the backend as a stateless fetch-only source and moving filtering logic to the client drastically improves perceived performance. The original architecture fetched data on every filter change, introducing high latency.
**Action:** Always separate data fetching (`loadData`) from data processing (`processData`). specific to this architecture: pre-parse Date objects during the single fetch to avoid repeated `new Date()` instantiation in render loops.

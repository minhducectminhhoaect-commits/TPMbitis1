## 2024-05-23 - Dashboard Performance & Caching
**Learning:** In a Single Page App (SPA) structure contained within a single HTML file, caching API responses globally (`dashboardCache`) and separating "fetch" from "filter/render" logic drastically reduces network requests. Additionally, hoisting invariant calculations (like `new Date()` for filter ranges) out of loops prevents O(N) redundant object creations.
**Action:** Always verify if a "Filter" button triggers a network request or just a local re-render. Split `loadData` into `fetchData` and `renderData` where possible.

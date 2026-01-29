## 2026-01-29 - Cache dashboard data & optimize date parsing
**Learning:** Separating data fetching from data processing/rendering enables instant client-side filtering and resetting, eliminating redundant network requests. Also, pre-parsing Date strings into Date objects immediately upon fetch prevents expensive `new Date()` calls inside filter/render loops.
**Action:** Identify `new Date()` calls inside loops over static data and hoist them to the data processing phase. Implement `loadData(force)` patterns to allow UI actions to reuse cached data.

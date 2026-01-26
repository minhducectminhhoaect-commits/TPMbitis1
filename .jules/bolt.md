## 2023-10-26 - Manual Caching in Vanilla JS
**Learning:** In this vanilla JS architecture without a state manager, frequent API calls (like dashboard filtering) must be manually cached in global variables to prevent network bottlenecks.
**Action:** Always check if a "Fetch" function can support a `forceRefresh` flag and use a global cache variable.

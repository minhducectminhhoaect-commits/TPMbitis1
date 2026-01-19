## 2023-10-27 - Dashboard Performance Optimization
**Learning:** Moving invariant date parsing outside of loops and caching parsed dates inside loops significantly reduces overhead, especially in O(N) filtering operations. Caching API responses for client-side filtering prevents redundant network requests and improves responsiveness.
**Action:** When implementing dashboards or lists with client-side filters, always implement a local cache for the raw data and separating the "fetch" logic from the "render/filter" logic.

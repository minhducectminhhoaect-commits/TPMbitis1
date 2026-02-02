## 2023-10-27 - Caching Data for Client-Side Filtering
**Learning:** Decoupling data fetching from data processing/rendering allows for massive performance gains when implementing client-side filters. By pre-parsing expensive objects (like Date) once at fetch time, we avoid repeated allocations during render cycles.
**Action:** Always check if a "Search" or "Filter" button really needs to hit the API, or if it can operate on cached data.

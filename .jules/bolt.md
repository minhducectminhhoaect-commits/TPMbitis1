## 2024-05-22 - Dashboard Data Caching
**Learning:** Google Apps Script web apps (exec URLs) often suffer from high latency (1-2s+). Client-side filtering that triggers a server round-trip for every change destroys user experience.
**Action:** Always separate 'Data Fetching' from 'Data Rendering' in this architecture. Cache the raw dataset in a global variable and only re-fetch on explicit refresh or screen entry. This turns O(N) network calls into O(1) network call + O(N) local memory ops.

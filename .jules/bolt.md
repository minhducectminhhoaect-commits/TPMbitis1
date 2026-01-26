## 2024-05-22 - Redundant Data Fetching in SPA
**Learning:** The Dashboard was re-fetching the entire dataset from Google Apps Script (slow backend) for every client-side filter change.
**Action:** Implemented a simple global variable cache (`dashboardCache`) and separated data fetching from processing. Pre-parsed dates into the cached objects to further optimize the filter loop (avoiding `new Date()` in O(n) loop).

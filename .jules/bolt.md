## 2026-01-31 - Dashboard Fetch-on-Filter
**Learning:** The dashboard was re-fetching the entire dataset from Google Apps Script every time a client-side filter was applied, causing significant latency and unnecessary network traffic.
**Action:** Implemented a global cache ('dashboardCache') and separated data fetching from processing logic, reducing network requests for filtering to zero.

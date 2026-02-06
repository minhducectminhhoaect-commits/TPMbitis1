## 2024-05-23 - HTML Patching and Dashboard Caching

**Learning:** Condensed HTML files with extremely long lines (2000+ chars) cause `git merge diff` tools to fail or behave unpredictably.
**Action:** Use Python scripts to perform precise string replacements or full-file overwrite when dealing with such files.

**Learning:** Client-side filtering of large datasets (Dashboard) was re-fetching data on every filter change.
**Action:** Implemented a `dashboardCache` and separated `loadDashboardData` (fetch) from `processDashboardData` (filter/render). This allows instantaneous filtering (0 network calls).

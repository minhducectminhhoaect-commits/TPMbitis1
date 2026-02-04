## 2026-02-04 - Separation of Fetch and Process
**Learning:** In simple SPAs where data is fetched and immediately processed in a callback, adding caching requires decoupling the data fetching logic from the processing logic. This allows the processing logic to be reused with cached data.
**Action:** When optimizing dashboard filtering, always extract the 'rendering/calculation' logic into a standalone function that accepts raw data as an argument.

## 2023-10-27 - Client-Side Filtering vs Server Fetch
**Learning:** The Dashboard was re-fetching the entire dataset from the API for every client-side filter operation (Date/VSM/Line). This causes unnecessary network latency and server load.
**Action:** Implemented client-side caching. Data is fetched once (or on demand), pre-processed (date parsing), and stored. Filtering operations now run instantly against the cached local dataset.

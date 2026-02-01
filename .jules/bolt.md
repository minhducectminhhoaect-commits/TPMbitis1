## 2024-05-23 - Single File App Optimization
**Learning:** Decoupling data fetching from processing in vanilla JS SPAs allows for massive performance wins via client-side caching.
**Action:** Always introduce a `processData` function separate from `fetchData` to enable instant filtering without network requests.

## 2024-05-23 - Modifying Large HTML Files
**Learning:** `replace_with_git_merge_diff` can fail on files with extremely long lines (minified code).
**Action:** Use Python scripts to perform precise string replacement on such files to avoid context matching errors.

## 2023-10-27 - Legacy JS Dashboard Optimization
**Learning:** In vanilla JS single-file apps, re-fetching data on every client-side filter action is a common anti-pattern. Global variable caching combined with pre-parsing expensive objects (like Dates) during the fetch phase significantly improves interactivity.
**Action:** When optimizing legacy dashboards, always separate data fetching (`loadData`) from data processing/rendering (`processData`) to enable client-side filtering without network hits.

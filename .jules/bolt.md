# Bolt's Journal

## 2024-05-22 - Initial Setup
**Learning:** Performance optimization requires a baseline. Always measure before optimizing.
**Action:** Create reproduction scripts to quantify bottlenecks.

## 2024-05-22 - Dashboard Caching
**Learning:** Parsing dates (`new Date()`) inside a filter loop that runs on every UI interaction is a significant hidden cost, especially with string parsing.
**Action:** Pre-parse invariant data (like dates) once upon fetching, storing them in the object (e.g., `_d_hu`) to allow cheap comparisons in loops.

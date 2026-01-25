## 2024-05-22 - Enhanced post utility for loading states
**Learning:** The global `post` function in this single-file app structure is a central point for UX improvements. Enhancing it to accept a button element allows for automatic "Loading..." state management (disable/restore text) across the entire app without repetitive code in every handler.
**Action:** When working in similar minimal environments, prioritize enhancing the central fetch/post utility to handle UI states (loading, error toasts) rather than updating individual call sites.

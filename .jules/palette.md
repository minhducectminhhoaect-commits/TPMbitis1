## 2024-05-23 - Reusable Async Loading Pattern
**Learning:** In Vanilla JS apps without a framework, manual UI state management (loading/disabled) for every API call is error-prone and often skipped.
**Action:** Centralized the loading state logic into the `post` utility function. By passing the button element, we get automatic disabled states and text feedback for free across the app.

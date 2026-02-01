## 2024-05-22 - Reusable Button State Pattern
**Learning:** In this vanilla JS app, button state management (loading/disabled) is often missed. The `onclick` handlers are inline.
**Action:** Pass `this` from the HTML `onclick` (e.g., `onclick="handler(this)"`) to the function. Update the global `post` utility to accept this button element and handle the loading state (disable text change) centrally. This avoids repetitive DOM querying and state logic in every function.

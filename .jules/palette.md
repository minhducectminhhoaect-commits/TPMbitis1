## 2023-10-27 - Vanilla JS Loading State Pattern
**Learning:** In legacy apps with inline `onclick` handlers, passing `this` to the function (e.g., `onclick="submit(this)"`) allows for robust, isolated loading state management (disable/text change) without querying the DOM or managing global state.
**Action:** Use this `(btn)` pattern for all async actions in vanilla JS projects to provide immediate feedback cheaply.

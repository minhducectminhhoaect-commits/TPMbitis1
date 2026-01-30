## 2023-10-27 - Missing Form Labels & Manual Loading States
**Learning:** The app relies heavily on placeholder attributes instead of explicit <label> elements, and async functions (like leaderCreate) lack built-in loading feedback.
**Action:** Systematically replace placeholders with <label class='input-label'> and pass 'this' (button) to submit handlers to enable manual loading state management.

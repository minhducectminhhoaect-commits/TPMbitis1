## 2026-01-31 - Immediate Feedback in Vanilla JS
**Learning:** Passing `this` in inline `onclick` handlers allows immediate UI feedback (loading state) without DOM queries, reducing code complexity and potential selector errors in simple apps.
**Action:** For vanilla JS apps, prefer `onclick='handler(this)'` over manual `document.querySelector` inside functions for button state management.

# Palette's Journal 🎨

## 2024-05-22 - Modal Accessibility Pattern
**Learning:** Modals in this application use a simple `.hidden` toggle without standard ARIA attributes. This makes them invisible to screen readers in terms of structure.
**Action:** When implementing modals, always include `role="dialog"`, `aria-modal="true"`, and `aria-labelledby` pointing to the modal title. Ensure close buttons have `aria-label`.

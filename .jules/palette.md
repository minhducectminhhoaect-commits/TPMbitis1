## 2024-05-23 - [Modal Accessibility Pattern]
**Learning:** Legacy modals using simple `div.hidden` toggles completely hide context from screen readers. Adding `role="dialog"`, `aria-modal="true"`, and `aria-labelledby` transforms them into accessible dialogs without needing a heavy UI library rewrite.
**Action:** Always inspect custom modal implementations for ARIA roles and label associations. Ensure close buttons use `aria-label` when the visual label is symbolic (e.g., 'X' or '&times;').

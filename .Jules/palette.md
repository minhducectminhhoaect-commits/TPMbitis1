## 2024-05-22 - Accessibility in Modal Dialogs
**Learning:** The application relies heavily on custom `div`-based modals which are completely invisible to screen readers (no `role="dialog"`), creating a "trap" where users don't know they've entered a new context.
**Action:** Always add `role="dialog"`, `aria-modal="true"`, and `aria-labelledby` when creating custom overlays, and ensure focus management is considered for future improvements.

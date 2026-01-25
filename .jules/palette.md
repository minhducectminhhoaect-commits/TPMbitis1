## 2024-05-22 - Accessibility Gaps in Compact Forms
**Learning:** Found a pattern where labels were visually present but programmatically unassociated (missing `for` attribute) or completely missing for compact inputs (Select/Input in Leader tab). Also, close buttons were using plain text "X" without ARIA labels.
**Action:** When auditing forms, check for `for` attribute association even if visual label exists. For compact inputs, enforce `aria-label`. Standardize close buttons to use `&times;` and `aria-label="Đóng"`.

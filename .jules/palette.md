## 2026-02-04 - Explicit Label Associations and Required Indicators
**Learning:** Users and screen readers struggle with inputs that rely solely on placeholders or unassociated text labels. Missing visual "required" indicators leads to frustration when form submission fails due to validation errors.
**Action:** Always programmatically associate labels using the `for` attribute and explicitly mark mandatory fields with both the `required` HTML attribute and a visual indicator (e.g., a red asterisk).

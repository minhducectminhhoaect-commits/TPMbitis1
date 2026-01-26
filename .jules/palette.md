## 2024-05-23 - [Form Accessibility in Compact Cards]
**Learning:** Even in "compact" card-based layouts (like the Leader screens), adding explicit `<label>` elements with the existing `.input-label` class significantly improves accessibility and clarity without breaking the visual hierarchy.
**Action:** Prefer converting placeholder-only inputs to Label + Input pairs whenever vertical space permits, using the standard `.input-label` class for consistency.

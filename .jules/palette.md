# Palette's Journal - Critical Learnings

## 2026-02-01 - Explicit Form Labeling
**Learning:** In compact mobile-first layouts, relying solely on placeholders for input labels causes context loss once data is entered. Explicit `<label>` elements are critical for both accessibility (screen readers) and usability (persistent context).
**Action:** Replace placeholder-only patterns with explicit `<label for="..." class="input-label">` paired with `required` visual indicators (`*`) for all form inputs.

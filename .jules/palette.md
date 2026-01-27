## 2024-05-23 - Accessibility Retrofit for Single-Page App
**Learning:** Legacy "scratch-built" modals (using simple `div` toggles) often completely lack semantic roles (`dialog`) and keyboard context (`aria-modal`), making them invisible or confusing to screen readers. Retaining visual simplicity while adding these attributes is a high-impact, low-risk win.
**Action:** When auditing single-file apps, immediately check custom modal implementations for `role="dialog"`, `aria-labelledby`, and labeled close buttons, as these are almost always missing in "jQuery-style" code.

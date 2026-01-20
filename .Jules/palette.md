## 2024-05-22 - Systemic Interaction Feedback
**Learning:** In vanilla JS apps, inconsistent loading states cause user confusion and double-submissions.
**Action:** Centralize UI feedback logic (loading/disabling) into the core data-fetching utility (`post`) rather than repeating it in every handler. This ensures 100% coverage and consistent behavior.

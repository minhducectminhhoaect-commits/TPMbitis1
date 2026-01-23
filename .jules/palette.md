## 2024-05-22 - Async Feedback Loop
**Learning:** Users often double-click submit buttons because they lack immediate feedback. In a vanilla JS/HTML app, centralized feedback logic in the API wrapper (like `post`) is more robust than scattering it across handlers.
**Action:** When implementing async actions, always pass the trigger element to the utility function to handle loading states automatically.

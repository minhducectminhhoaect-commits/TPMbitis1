## 2026-02-05 - [Loading State Patterns in Vanilla JS]
**Learning:** In vanilla JS apps without a framework, passing `this` (the button) from `onclick` handlers to a global API wrapper is a low-overhead way to retrofit loading states across many forms.
**Action:** Use `function submit(btn)` signature and `btn.innerText`/`disabled` toggling in the fetch promise chain.

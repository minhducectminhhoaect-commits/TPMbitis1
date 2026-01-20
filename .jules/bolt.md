
## 2024-05-22 - Default Arguments in Call Chains
**Learning:** Adding a default argument to a function (e.g., `resetFilters(forceRefresh=false)`) is not enough if the caller (`showDashboard`) relies on the function's previous behavior (which might have been implicit). Always check the entire call chain to ensure the intended value (e.g., `true`) is passed down correctly. In this case, `showDashboard` needed to explicitly pass `true` to `resetFilters` to ensure data freshness on entry.
**Action:** When adding a parameter with a default value, grep for all call sites and verify if any of them *intend* to override the default, especially in "reset" or "initialization" flows.

## 2024-05-22 - Mocking Global Functions in Playwright
**Learning:** When mocking a global function defined in the page's HTML (e.g., `function post() {...}`), using `page.add_init_script` is often ineffective because the page's script execution overwrites the mock.
**Action:** Use `page.evaluate()` to overwrite the global function *after* `page.goto()` but *before* triggering the action that uses it.

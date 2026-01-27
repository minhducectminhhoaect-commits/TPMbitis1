## 2024-05-22 - Form Accessibility and Labels
**Learning:** Relying on placeholders instead of explicit labels creates accessibility barriers and loss of context for users. Additionally, "required" fields need both visual cues (like `*`) and the `required` HTML attribute to communicate validation needs effectively to both sighted users and assistive technology.
**Action:** Always implement explicit `<label>` elements with `for` attributes and matching `required` attributes + visual indicators for mandatory fields.

## 2024-05-23 - Visual Indicators and Validation Mismatch
**Learning:** Adding visual "required" indicators (red asterisk) to UI without updating the underlying validation logic creates a confusing user experience. Users see a field as mandatory but the system might accept empty values.
**Action:** Always ensure that any visual "required" change is accompanied by strict validation checks in both HTML (`required` attribute) and JavaScript logic.

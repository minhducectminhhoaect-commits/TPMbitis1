
## 2024-05-22 - Form Accessibility & File Handling
**Learning:** Dense HTML files with CRLF require strict binary/newline-preserving read/write operations to avoid corruption. Line-based patching is unreliable.
**Action:** Always use full-file read/modify/write with `newline=''` for `index.html`.
**Learning:** Adding explicit labels to compact forms significantly improves scannability and accessibility without breaking layout if using standard classes (`.input-label`).
**Action:** Audit other forms (Tech, Modal) for similar label upgrades in future.

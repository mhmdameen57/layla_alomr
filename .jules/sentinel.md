## 2026-06-26 - Security Regression and Restoration
**Vulnerability:** Security meta-tags (CSP, Referrer-Policy) and foundational files were missing after a UX update.
**Learning:** UX-focused updates can accidentally revert security hardening if not carefully merged with the security baseline.
**Prevention:** Periodically verify the presence of security meta-tags and foundational files using automated verification scripts.

## 2026-06-27 - Content Security Policy and Meta Tag Hardening
**Vulnerability:** Inconsistent application of security meta-tags and potential for XSS via lack of strict CSP enforcement during rapid UI iterations.
**Learning:** Security posture must be continuously re-evaluated and synchronized with every UI change to maintain integrity.
**Prevention:** Integrate CSP hash calculation and meta-tag verification into the standard pre-deployment or pre-commit workflow.

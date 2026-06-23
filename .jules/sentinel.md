## 2026-06-21 - CSP Hardening
**Vulnerability:** Weak default CSP.
**Learning:** Adding Trusted Types and strict hashes improves defense.
**Prevention:** Use SHA-256 for all inlined assets.

## 2026-06-22 - Security Regression Prevention
**Vulnerability:** UX updates frequently overwrite security meta-tags and foundational files.
**Learning:** A "Security Foundation" commit is necessary to restore .gitignore, SECURITY.md, and CSP headers after Palette agent interventions.
**Prevention:** Always verify the presence of security meta-tags and foundational files after any UX-focused PR.

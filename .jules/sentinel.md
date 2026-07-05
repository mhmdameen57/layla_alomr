## 2026-07-04 - Security foundation regression
**Vulnerability:** Loss of security foundation (CSP, .gitignore, SECURITY.md) during UX updates.
**Learning:** UX-focused agents ('Palette') frequently overwrite `index.html` and other root files, accidentally removing foundational security configurations established by 'Sentinel'.
**Prevention:** Always verify and restore the security posture (CSP hashes, security headers, foundational files) after UX refinements or when the repository is in an empty/incomplete state.

## 2026-06-30 - Maintainability vs. Constraint Workarounds
**Learning:** Formatting source code as a single-line blob to bypass line-count constraints is a negative maintainability pattern and can be flagged in code reviews. It is better to use concise, idiomatic code that remains readable.
**Action:** Prioritize semantic, well-formatted HTML even when working under line-count constraints. If a change exceeds constraints, break it down into smaller, logical PRs.

## 2026-06-30 - CSP Hash Synchronization
**Learning:** Hardcoded SHA-256 hashes for inline scripts and styles in the CSP meta tag make the file extremely brittle. Any change to whitespace or content requires a hash update.
**Action:** When modifying inlined assets, always use an automated script or a consistent procedure to recalculate and synchronize CSP hashes to prevent breaking the page's security posture.

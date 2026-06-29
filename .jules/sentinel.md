## 2026-06-28 - Establishing Security Foundation
**Vulnerability:** Lack of a clear security disclosure policy and missing foundational security documentation.
**Learning:** Even a minimal repository benefits from a security-first approach by establishing clear reporting channels.
**Prevention:** Always include a `SECURITY.md` file in the root of the repository to ensure responsible disclosure of vulnerabilities.

## 2026-06-29 - Recurring Security Regression Pattern
**Vulnerability:** Frequent removal of security meta-tags (CSP, Referrer-Policy) and foundation files by UX-focused updates.
**Learning:** In a collaborative environment without CI enforcement, security posture can be easily regressed by agents focusing on non-security tasks.
**Prevention:** Sentinel must periodically verify and restore the security foundation from history and ensure CSP hashes are synchronized with the latest HTML structure.

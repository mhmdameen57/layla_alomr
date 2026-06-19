## 2026-06-13 - CSP Meta Tag Limitations
**Vulnerability:** Clickjacking protection using `frame-ancestors 'none'` is ineffective when implemented via a `<meta>` tag.
**Learning:** The CSP `frame-ancestors` directive is explicitly disallowed in `<meta http-equiv="Content-Security-Policy">` tags by the CSP specification and is ignored by browsers. It must be sent as an HTTP response header.
**Prevention:** For static sites without server-side header control, use legacy `X-Frame-Options` (if possible via hosting provider) or frame-busting JavaScript as a fallback, and recognize that meta-tag CSP has significant limitations compared to header-based CSP.

## 2026-06-17 - Establishing Foundational Security Layer
**Vulnerability:** New projects often lack basic security controls like `.gitignore` for secrets and `SECURITY.md` for disclosure, leading to accidental leaks or public zero-day reports.
**Learning:** Establishing these files early, alongside a restrictive CSP, sets a "secure by default" posture that protects the project as it grows.
**Prevention:** Always include a `.gitignore` targeting sensitive files and a `SECURITY.md` with a private reporting channel in the initial project setup.

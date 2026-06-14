## 2024-06-12 - Establishing Security Policy Foundation
**Vulnerability:** Lack of a clear reporting channel for security vulnerabilities can lead to public disclosure of critical issues before they can be patched.
**Learning:** Providing a direct, private path for security researchers to report findings is a fundamental step in defensive posture, especially for projects in early development.
**Prevention:** Always include a `SECURITY.md` file with a private reporting mechanism (like GitHub Security Advisories) to facilitate responsible disclosure.

## 2026-06-13 - CSP Meta Tag Limitations
**Vulnerability:** Clickjacking protection using `frame-ancestors 'none'` is ineffective when implemented via a `<meta>` tag.
**Learning:** The CSP `frame-ancestors` directive is explicitly disallowed in `<meta http-equiv="Content-Security-Policy">` tags by the CSP specification and is ignored by browsers. It must be sent as an HTTP response header.
**Prevention:** For static sites without server-side header control, use legacy `X-Frame-Options` (if possible via hosting provider) or frame-busting JavaScript as a fallback, and recognize that meta-tag CSP has significant limitations compared to header-based CSP.

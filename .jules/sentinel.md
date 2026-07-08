## 2026-07-06 - Security foundation restoration
**Vulnerability:** Loss of security foundation (CSP, .gitignore, SECURITY.md) during UX updates.
**Learning:** UX-focused agents ('Palette') frequently overwrite root files, accidentally removing foundational security configurations established by 'Sentinel'.
**Prevention:** Always verify and restore the security posture (CSP hashes, security headers, foundational files) after UX refinements or when the repository is in an empty/incomplete state.

## 2026-07-06 - Enhanced privacy and defense-in-depth
**Vulnerability:** Information leakage through DNS prefetching and broad CSP defaults.
**Learning:** Even with `default-src 'none'`, explicitly disabling DNS prefetching and specifying `none` for unused resource types like `font-src` and `media-src` provides better privacy and consistent cross-browser enforcement.
**Prevention:** Implement `x-dns-prefetch-control: off` and maintain granular `none` directives in the CSP for all unused resources.

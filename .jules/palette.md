## 2026-07-02 - Layout Stability and Tooltip Consistency
**Learning:** Toggling button text (e.g., 'Copy' to 'Copied!') without a fixed `min-width` causes Cumulative Layout Shift (CLS). Synchronizing the `title` attribute with `aria-label` ensures desktop mouse users receive the same state feedback as screen reader users.
**Action:** Always apply `min-width` to dynamic buttons and update `title` alongside ARIA labels during state transitions.

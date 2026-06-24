## 2026-06-24 - Accessible Feedback for Copy Actions
**Learning:** Using `aria-live="polite"` combined with a dedicated text span for feedback (e.g., "Copied! ✨") ensures the state change is announced to screen readers while preserving visual consistency and interactive icons.
**Action:** Always wrap button text in a separate span when implementing dynamic feedback to avoid destroying the DOM structure of icons and to provide a stable hook for screen readers.

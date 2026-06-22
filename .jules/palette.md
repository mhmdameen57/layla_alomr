## 2026-06-22 - Animation Play State on Hover
**Learning:** Infinite CSS animations can override individual transform properties on hover. Setting `animation-play-state: paused` on the `:hover` state ensures that hover transforms (like `scale`) are applied correctly without being reset by the next animation frame.
**Action:** Always pause infinite animations on hover when applying conflicting transforms to interactive elements.

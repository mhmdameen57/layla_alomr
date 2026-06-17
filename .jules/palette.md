## 2026-06-17 - Prevent Layout Shift with scrollbar-gutter
**Learning:** In centered minimalist designs, the appearance or disappearance of a scrollbar can cause a noticeable horizontal layout shift (jank). Using `scrollbar-gutter: stable` reserves space for the scrollbar even when it's not needed, ensuring a stable and consistent centering of content.
**Action:** Always include `scrollbar-gutter: stable` in the `:root` or `html` selector for centered landing pages to improve visual stability.

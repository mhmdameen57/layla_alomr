## 2026-06-28 - Staggered Entrance Animations
**Learning:** Staggered entrance animations (0.1s increments) significantly enhance the perceived quality of a minimal landing page by guiding the user's eye from the most important element (H1) to the call-to-action (buttons).
**Action:** Use CSS `animation-delay` on direct children of `<main>` to create a cohesive reveal effect, ensuring `prefers-reduced-motion` is respected.

## 2026-06-28 - Mailto Link Accessibility
**Learning:** Generic "Say Hello" mailto links with icons benefit from `aria-label="Send an email to [Name]"` to provide clear context for screen reader users, especially when the visual context is minimal.
**Action:** Always provide descriptive `aria-label` for primary contact links to improve navigational clarity for assistive technology.

## 2026-06-29 - Layout Shift Prevention for JS-Enhanced Elements
**Learning:** Initializing interactive elements (like a "Copy" button) with their default state in the HTML rather than relying on JavaScript to populate them prevents layout shifts and ensures a functional baseline for users on slow connections or with scripts disabled.
**Action:** Provide meaningful default text, icons, and ARIA labels in source HTML for elements that will be dynamically updated by JavaScript.

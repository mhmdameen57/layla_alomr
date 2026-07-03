## 2026-07-03 - [Micro-UX Button State Feedback]
**Learning:** Providing immediate visual feedback for success states (like toggling an icon to a checkmark) significantly improves the perceived reliability of a feature like "Copy to Clipboard". Wrapping the icon in a dedicated span allows for surgical DOM updates without disturbing the button's layout or label.
**Action:** Always pair text feedback with a visual icon change for high-impact confirmation of user actions.

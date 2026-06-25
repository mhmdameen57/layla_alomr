## 2026-06-25 - Accessible Feedback with Dynamic ARIA Labels
**Learning:** For interactive buttons that change text (like "Copy" to "Copied!"), providing an `aria-live` region isn't always enough if the button's name (accessible name) is overridden or ignored. Updating the `aria-label` simultaneously ensures the current state is explicitly announced and remains discoverable for screen reader users.
**Action:** Always pair visual text changes with corresponding `aria-label` updates on interactive elements to maintain a clear and consistent accessible state.

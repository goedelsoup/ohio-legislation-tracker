# Code Section — actions

- `yidam query 'code-change -modifies-> code-section'` — every bill version that touches a section
- Connector `ohio-revised-code` (stub) — fetches section text and pins it through the `archive` pack.
- Calculator `section-collision` (declared) — sections touched by more than one live version.

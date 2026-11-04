# Official — actions

- `yidam query 'legislative-action -taken-by-> official'`
- `yidam query 'official -holds-> organization'`
- Transition: set `left_office` when a tenure ends, and add the successor with `took_office`; `interval-overlap` refuses two holders of one office at once.

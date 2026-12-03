# War Room Tapes

Daily Tapes and Sunday Scans for the War Room Discord, served at https://warroomscans.github.io

- `daily/YYYY-MM-DD/` and `sunday/YYYY-MM-DD/`: one page per tape
- `tapes.json`: the archive list the home page reads
- `tools/publish.py`: adds a tape (`python3 tools/publish.py daily 2026-12-03 tape.html "Title" "Description"`)
- `.github/workflows/notify.yml`: when a new tape is pushed, waits for the site to update and posts the link to Discord using the `DISCORD_WEBHOOK` secret

For information and entertainment only. Not financial advice.

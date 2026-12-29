# zapret-discord-youtube

Upstream: https://github.com/Flowseal/zapret-discord-youtube

## 2026-12-29 — fixed

- Version: 2.0.0
- Assets:
  - `zapret-discord-youtube-2.0.0.zip` (1795072 bytes) sha256 `d684dd566ff286a4c4fc5615e06455058859f01e98142e2853468a9509ac3d70` (hash_source: asset_digest)
- File listing (top level / bin level, truncated where noted):
  - `general.bat + general (ALT*).bat strategies`
  - `service.bat`
  - `bin/winws2.exe`
  - `bin/WinDivert.dll + WinDivert64.sys`
  - `lists/*.txt`
  - `lua/*.lua`
  - `utils/ (76 total)`
  - total_files: 76
- Verified bin: bin/winws2.exe (alias winws2)
- Verified extract_dir: zapret-discord-youtube-2.0.0
- Official install: Download release zip/rar, unblock, run a general*.bat strategy; service.bat Install Service for autostart.
- Install script notes: service.bat self-elevates (RunAs), installs zapret + WinDivert services, toggles game-filter/ipset flags; strategies need admin + driver; remove services before uninstall.
- Conclusion: fixed. Old bin bin/winws.exe does not exist (now winws2.exe); switched tar.gz to official zip, bin winws2 alias, shortcuts to service/general bat, persist lists, description + admin/service/driver notes.

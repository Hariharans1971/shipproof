# Development Environment Discovery Inventory

- **Discovery Date:** `2026-12-09`
- **Host OS:** Microsoft Windows (`Win32NT 10.0.26300.0`)
- **Workspace:** `c:\Users\harih\shipproof`

| Tool / Runtime | Detected Version / Details | Location(s) | Classification | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Windows OS** | `10.0.26300.0` (`Win32NT`) | Host OS | **Installed and compatible** | `Get-CimInstance` blocked in sandbox; `[System.Environment]::OSVersion` verified. |
| **PowerShell (Desktop)** | `5.1.26100.10068` | Built-in Windows PowerShell | **Installed and compatible** | Lacks `&&`/`||` chaining; scripts must support PS 5.1 or use Node/Python. |
| **PowerShell 7+ (`pwsh`)** | Not found | N/A | **Missing (Optional)** | Not required if scripts are PS 5.1 + Node/Python cross-platform. |
| **Git** | `2.53.0.windows.1` | `C:\Program Files\Git\cmd\git.exe` | **Installed and compatible** | `.gitattributes` enforces LF on `.specify/scripts/powershell/*.ps1`. |
| **Node.js** | `v24.22.1` (Maintenance LTS) | `C:\Program Files\node.exe` | **Installed and compatible** | Satisfies Next.js `16.5.x`, Turborepo `2.x`, Vitest `5.x`. Latest Active LTS is Node 26. |
| **npm** | `11.6.2` | `C:\Users\harih\AppData\Roaming\npm\npm.cmd` (also `C:\Program Files\npm.cmd`) | **Installed and compatible** | Two npm shims on PATH (`AppData\Roaming\npm` precedes `Program Files`). |
| **pnpm** | `10.19.0` | `C:\Users\harih\AppData\Roaming\npm\pnpm.cmd` | **Installed and compatible** | Functional for `SPEC-003`; latest upstream is `12.28.0` (upgrade optional). |
| **Corepack** | Present (`corepack.cmd`) | `C:\Program Files\corepack.cmd` | **Optional** | Not needed when `pnpm` is installed globally; `packageManager` field still recommended. |
| **Python** | `3.13.1` | `C:\Python313\python.exe` | **Installed and compatible** | Also `AppData\Local\Python\bin\python.exe` and `WindowsApps\python.exe` stubs present; `C:\Python313` is primary. |
| **Python Launcher (`py`)** | `-V:3.13 *` | `C:\windows\py.exe` | **Installed and compatible** | Resolves cleanly to `C:\Python313\python.exe`. |
| **uv** | `0.12.4` (`x86_64-pc-windows-msvc`) | `C:\Users\harih\.local\bin\uv.exe` | **Installed and compatible** | Supports `[tool.uv.workspace]` and `uv.lock`; latest upstream is `0.13.13` (upgrade optional). |
| **Docker** | `29.9.3` (build `5457199`) | `C:\Users\harih\AppData\Local\Programs\DockerDesktop\resources\bin\docker.exe` | **Deferred to `SPEC-004`** | Installed; daemon/container provisioning not used in `SPEC-003`. |
| **Docker Compose** | `v5.7.0` | Docker CLI plugin | **Deferred to `SPEC-004`** | Available via `docker compose`; not invoked in `SPEC-003`. |
| **WSL** | WSL 2 (`docker-desktop` Stopped) | `C:\windows\system32\wsl.exe` | **Installed (WSL 2)** | Blocked inside sandbox (`Wsl/E_ACCESSDENIED`); verified outside sandbox. |
| **Ubuntu (WSL Distro)** | Not installed | N/A | **Missing (Optional / Deferred)** | Only `docker-desktop` distro exists; Linux CI (`SPEC-005`) and Docker (`SPEC-004`) cover Linux parity. |
| **Bash** | WSL stub (`C:\windows\system32\bash.exe`) | System32 + Git Bash | **Optional** | Do not assume POSIX `bash` in `package.json` or `turbo.json` scripts. |

### Conflicting / Multi-Path Observations
- Multiple `python.exe` / `python3.exe` entries exist (`C:\Python313\`, `AppData\Local\Python\bin\`, `WindowsApps\`). `uv` virtualenvs (`.venv`) eliminate global PATH ambiguity during development.
- `pnpm -v` inside strict workspace sandbox fails with `EPERM` when walking up to `C:\Users\harih\package.json`; once root `package.json` exists in `c:\Users\harih\shipproof`, `pnpm` stops at the workspace root.

# Changelog

All notable changes to ELFCrack are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [7.0.0] - 2026-10-03

### Added
- Per-module submenu with 4 options: run / guide / full / back
- `full` mode for all 24 modules (deeper analysis than normal mode)
- Return to the same module's submenu after each run (loop)
- Visual consistency with v4 (red/cyan palette, `╔═══╗` boxes)
- New module: `sections` (visual section map with size bars)
- New module: `strings_utf16` (UTF-16 strings for Java/Windows binaries)

### Changed
- Unified 24 modules in a single file
- Rewrote guides with extended format
- Improved `objdump full` (headers + sections + symbols + disassembly in one file)
- Improved `readelf full` (8 sub-analyses in one report)
- Improved `strings full` (grouped by minimum length)

### Removed
- Login (SHA-256 + salt)
- AES-256 encryption with `build.sh` + `loader.py`

## [6.0.0] - 2026-09-28

### Added
- 24 modules total (16 new)
- Extended per-module guides
- New modules: `readelf`, `nm`, `sections`, `imports`, `exports`, `relocs`,
  `dynamic`, `notes`, `hexdump`, `binwalk`, `yara`, `hashes`, `packer`,
  `strings_utf16`, `syscalls`, `diff`
- Multi-architecture support

### Changed
- Refactored module system
- Improved banner

## [5.0.0] - 2026-09-20

### Added
- `ascii` module (3 modes: strings / block / real newlines)
- `entropia` module (visual detection of encrypted zones)
- `dlp` module (sensitive data detection)
- `multi` pipeline (all modules in one report)

## [4.0.0] - 2026-09-15

### Added
- Login with SHA-256 + salt
- AES-256 encryption via `build.sh` + `loader.py`
- `descifrar.sh` for recovering the source
- 8 base modules: `objdump`, `strings`, `ascii`, `entropia`,
  `dlp`, `forense`, `radare2`, `decompile`
- Metasploit-style banner and menu

## [1.0.0] - 2026-09-01

### Added
- Initial release
- Basic `objdump` and `strings` wrappers

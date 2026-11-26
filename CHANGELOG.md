# Changelog
Format : [Keep a Changelog](https://keepachangelog.com/) · versions : [SemVer](https://semver.org/).

## [0.2.2]
### Fixed
- Security: Protect `/api/stats` with auth token.
- Security: Harden XML sanitization to prevent XXE.
- Security: Address Bandit high-severity findings (SHA1).
- Fix: Store uploaded CVs correctly in JOBDECK_HOME.

## [0.2.1] - 2026-11-26
### Fixed
- Zero-friction first launch: running `jobdeck serve` on a fresh machine auto-creates a starter profile (manual mode) instead of crashing.

## [0.2.0]
### Added
- `jobdeck init` : assistant en 4 questions (FR/EN), mode non interactif (`--yes`) pour Docker et CI.
- `jobdeck doctor` : vérifie Python, profil, IA, sources et base en parallèle ; `--offline`, `--json`, code de sortie utilisable en CI.
- `jobdeck serve` : refuse d'écouter hors localhost sans `JOBDECK_TOKEN` ; `jobdeck token`, `jobdeck paths`.
- Packaging (`pipx install jobdeck`), Dockerfile et `docker-compose.yml`.
- `BaseJobSource.ping()` pour le diagnostic des sources.
### Changed
- Les erreurs HTTP des fournisseurs LLM n'incluent plus le corps de la réponse (jamais de secret réaffiché).

## [0.1.0]
- Couche universelle : `profile.yaml`, sources en plugins, `LLMProvider` (Gemini, compatible OpenAI, Anthropic, mode manuel), mode copier-coller.

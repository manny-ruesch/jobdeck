<p align="center">
  <img src="https://raw.githubusercontent.com/manny-ruesch/jobdeck/main/docs/assets/noir-webling-demo.gif" width="760" alt="JobDeck Command Center">
</p>

<h1 align="center">JobDeck</h1>

<p align="center">
  <b>Any job search. Any LLM. Zero API key required.</b><br>
  A private, local command center for your job search with direct ATS scanning, ghost-job detection, profile scoring, and native ATS-safe PDF generation.
</p>

<p align="center">
  <img src="https://github.com/manny-ruesch/jobdeck/actions/workflows/ci.yml/badge.svg" alt="CI">
  <img src="https://img.shields.io/badge/python-3.11+-blue.svg" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License MIT">
  <img src="https://img.shields.io/badge/tests-218%2B-success.svg" alt="218+ tests">
</p>

<p align="center">
  English | <a href="README.fr.md">Français</a>
</p>

## Start in 60 seconds

**Option A (Temporary / Try it out):**
```bash
uvx --from git+https://github.com/manny-ruesch/jobdeck jobdeck serve
```

**Option B (Install & Configure):**
```bash
pipx install git+https://github.com/manny-ruesch/jobdeck
jobdeck init
jobdeck doctor
jobdeck serve
```

On **Windows** (from a cloned repo), you can double-click `start_command_center.bat`.
For **Docker** users, check the [Self-host on a NAS or VPS](#self-host-on-a-nas-or-vps-docker) section below.

## Why JobDeck?

- **Zero-API-Key Mode:** Use your existing ChatGPT, Claude, or Gemini subscription. Just copy and paste. If an LLM response gets cut off mid-way, JobDeck automatically recovers the missing offers on the next prompt.
- **Built-in Sources**: **11 source engines (Ashby, Greenhouse, Lever, SmartRecruiters, Workable, WTTJ, Remotive, WWR, Jobicy, HN, Adzuna) + 50+ configured target company boards**. Additionally, auto-discovers direct company ATS boards with `jobdeck discover`. Identifies ghost/reposted jobs and highlights skill gaps with `jobdeck radar`, and matches connections with `jobdeck referrals`.
- **Standalone Local Web UI (`:5070`) + Native A4 ATS PDF Engine:** A full 4-column Kanban and sortable table entirely powered by a local SQLite database. Generates 100/100 ATS-compatible PDFs natively in Python—no LaTeX or Node dependencies required.

| SaaS Trackers ($29–$49/mo) | Agentic CLI Suites (e.g. career-ops) | **JobDeck (MIT, Local)** |
|:---|:---|:---|
| Locked into a subscription | Paid coding CLI subscription or API key | **$0 extra — existing ChatGPT/Claude/Gemini chat, free API, or local Ollama** |
| SaaS UI, zero local ownership | CLI / Markdown wrappers | **Real Local Web UI (Kanban/Table, SQLite)** |
| Weak AI formatting / Docx | LaTeX / Node / Pandoc dependencies | **Zero-LaTeX native A4 ATS PDF Engine** |
| General tech jobs only | Tech-focused | **Universal (Tech, Nurse, Finance, Legal, etc.)** |
| Black-box job freshness | Token-heavy prompt checks | **Tokenless ATS Anti-Ghost Detection** |

## Zero-API-Key: Use the subscription you already pay for

Most tools ask for an API key, which is a separate, pay-per-use product. **Manual mode** does not.

```
  scan boards ─▶ rank with YOUR profile ─▶ batch of 10 offers becomes ONE prompt
                                                        │
        scores, reasons, pitches  ◀─ paste the JSON back ◀─ paste the prompt into ChatGPT / Claude / Gemini
```

Click **Export the batch for my LLM** and copy the prompt. Paste it in the chat you already use (works from your phone too), then paste the JSON reply back into JobDeck. It never logs into your accounts and never touches your session. If the answer gets cut off, the tool keeps every finished entry and builds a follow-up prompt for **only the missing offers**. 

## Built for any job search (not just tech)

Everything personal lives in one `profile.yaml`: target roles, seniority, remote or on-site, eligible regions, languages, salary floor, companies to avoid, and your own hard rules. Same engine, different people:

```yaml
search:                                    # a nurse in Lyon                          # a remote automation engineer
  titles: {primary: [infirmier, IDE]}      #   ...                                    #   [automation engineer, revops]
  work_mode: {remote: any, cities: [Lyon]} #                                          #   {remote: required}
```

A typo such as `seniorty` is rejected with a suggestion, never silently ignored. Every score comes with its reasons.

## 1-Click ATS CV, Cover Letter & Warm Intros

For every qualified offer, the Command Center generates ready-to-send documents directly on your Desktop:

- **100/100 ATS-Safe Tailored CV (`cv_tailor.py`)**: Strict single-column linear reading flow (Workday, Greenhouse, Lever, Ashby, Taleo compatible), with automatic keyword alignment and bolding from the job description. Built-in ATS self-audit and zero fabricated facts.
- **Executive Cover Letter (`cover_letter_generator.py`)**: Tailored to the company's operational challenges and rendered to a clean A4 vector PDF.
- **Warm Intros (`jobdeck referrals`)**: Matches your local `Connections.csv` to find intro targets.
- **Market Intelligence**: Run `jobdeck radar` for cross-offer lexical gap analysis, or `jobdeck discover` to probe direct ATS sources.

## Supported sources

| Source | Type | API key | Remote only | Good for | Status |
|---|---|---|---|---|---|
| **Remotive** (`remotive`) | by keyword | none | yes | remote jobs, tech and non-tech | ✅ built in |
| **Adzuna** (`adzuna`) | by keyword | free key | no | on-site and remote, many countries | ✅ built in |
| **Greenhouse** (`greenhouse`) | company boards | none | no | following specific employers | ✅ built in |
| **Ashby** (`ashby`) | company boards | none | no | AI scaleups, modern SaaS & PMEs | ✅ built in |
| **Lever** (`lever`) | company boards | none | no | scaleups & direct ATS boards | ✅ built in |
| **SmartRecruiters** (`smartrecruiters`) | company boards | none | no | European & enterprise ATS boards | ✅ built in |
| **Workable** (`workable`) | company boards | none | no | fast-growing startups & PMEs | ✅ built in |
| **Welcome to the Jungle** (`wttj`) | by keyword | none | no | French & European scaleups | ✅ built in |
| **We Work Remotely** (`wwr`) | RSS feeds | none | yes | global remote programming & ops | ✅ built in |
| **Jobicy** (`jobicy`) | JSON feed | none | yes | curated remote opportunities | ✅ built in |
| **Hacker News** (`hn`) | founder thread | none | no | YC startups & founder-direct roles | ✅ built in |
| Your own | plugin | any | any | anything with an API or a feed | 🧩 [~30 lines](docs/ADD_A_SOURCE.md) |
| LinkedIn scrapers | stealth | none | no | | ⚠️ not included: opt-in only, check each site's terms |

One source breaking never stops the others, and `jobdeck doctor` tells you which one and why.

## Use any LLM

| You have | Choose | Cost |
|---|---|---|
| A ChatGPT, Claude or Gemini **subscription** | `manual` | what you already pay |
| A **Gemini** key | `gemini` | free tier or pay-per-use |
| An OpenAI, OpenRouter, Groq or Mistral key | `openai`, `openrouter`, `groq`, `mistral` | pay-per-use |
| An **Anthropic** API key | `anthropic` | pay-per-use |
| A computer with a decent GPU or CPU | `ollama` (local, free, private) | electricity |

Model names change fast, so none is hard-coded: `jobdeck init` picks a current one from what your key can use, and `jobdeck doctor` tells you when one is retired and what to switch to. Heads-up: a free API tier may use your prompts to improve the provider's products. Read your provider's terms, or use `ollama` for full privacy.

## Self-host on a NAS or VPS (Docker)

```bash
git clone https://github.com/manny-ruesch/jobdeck && cd jobdeck
echo "JOBDECK_TOKEN=$(python3 -c 'import secrets;print(secrets.token_urlsafe(32))')" > .env
docker compose run --rm command-center jobdeck init     # once: answers 4 questions
docker compose up -d                                    # Command Center on http://127.0.0.1:5070
```

The port is bound to `127.0.0.1` on purpose. Reach it from elsewhere through a reverse proxy with HTTPS or a private network such as Tailscale, never by opening the raw port. Keep the data volume on a **local disk**, not an SMB/NFS share (SQLite does not like network filesystems).

## Privacy & Security

- **Strictly Local Storage:** Your CV, contact details, notes, and the entire SQLite database stay exclusively on your machine.
- **Secure Credentials:** API keys live in a local `.env` readable by you only. They are hidden during input and never written to `profile.yaml` or logged by `jobdeck doctor`.
- **Protected Network Interface:** `jobdeck serve` refuses to listen beyond `127.0.0.1` without an access token (`JOBDECK_TOKEN`). Generate one securely with `jobdeck token`.
- **Zero App Telemetry:** The application itself contains absolutely no tracking, no analytics, and does not automatically apply for jobs. (Note: the local Web UI does fetch its required rendering assets—Google Fonts, Mermaid.js, and GSAP—from public CDNs).

## Contributing

Bug reports, new sources and translations are very welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). The quickest first contribution is a source: [docs/ADD_A_SOURCE.md](docs/ADD_A_SOURCE.md).
Security issue? Please read [SECURITY.md](SECURITY.md) first. Released under the [MIT License](LICENSE).

<p align="center"><sub>Made with a spider named Noir Webling. 🕷️</sub></p>

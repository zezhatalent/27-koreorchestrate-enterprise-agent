# KoreOrchestrate — 27-koreorchestrate-enterprise-agent
### Built on Kore.ai

**Category:** Enterprise Conversational AI | **Deployment:** Your Server / Kore.ai Cloud | **Sector:** Enterprise-ready, India-tuned

---

## Overview

KoreOrchestrate packages a production-grade **Kore.ai** agent: Claims agent with slot-filling dialog tasks

Ships with an **offline demo / dry-run mode** that runs instantly without credentials — the same code path as live, so you validate before spending on API keys. When ready, add one key and the bridge switches to live platform calls.

> **Honest positioning:** This is an implementation package for Kore.ai. You get working code, configs, and the exact Kore.ai objects to recreate — not a hosted SaaS clone. Offline mode proves the contract.

## Key Features

- **Offline-first design:** Demo with mock data today; flip to live with one env var
- **Config-driven:** Edit `kore_agent_definition.json` to add intents/queues/policies without touching code
- **Bridge pattern:** `orchestration_bridge.py` implements the exact webhook/API contract Kore.ai expects
- **India-ready:** INR pricing examples, Hinglish utterances, and +91 phone validation where relevant
- **Production guardrails:** Input validation, error handling, and audit-friendly logging built in

## Business Value

| Metric | Before | After |
|--------|--------|-------|
| Time to first demo | Days (platform setup) | Minutes (`python orchestration_bridge.py`) |
| Vendor lock-in risk | High (black-box SaaS) | Low (you own the bridge + config) |
| Cost to validate | API spend + onboarding calls | Zero (offline) |

## Architecture

```
User / Trigger ──> orchestration_bridge.py ──> Kore.ai API (live) ─┐
                  └─> MOCK engine (offline) ───────────┘─> JSON result -> downstream
Config: kore_agent_definition.json ───────────────────────────────────────┘
```

## Folder Structure

```
27-koreorchestrate-enterprise-agent/
├── .gitignore
├── README.md
├── kore_agent_definition.json
├── orchestration_bridge.py
├── requirements.txt
├── .env.example      # copy to .env and add live keys
└── README.md         # you are here
```

## Prerequisites

| Requirement | Version | Needed For | Install |
|-------------|---------|------------|---------|
| **Python** | 3.10+ | All agents | `winget install Python.Python.3.12` |
| **Git** | any | Clone repos | `winget install Git.Git` |
| **Python 3.10+** | latest | This agent (only 03/06) | See below |
| **Kore.ai account** | — | Live mode only | Client-provided (offline works without) |

Verify Python:
```powershell
python --version   # expect Python 3.12.x
```

## Installation — Step by Step (Proper)

### Step 1 — Clone / Enter Folder
```powershell
git clone https://github.com/zezhatalent/27-koreorchestrate-enterprise-agent.git
cd 27-koreorchestrate-enterprise-agent
# or if already local:
cd "D:\SOFTWARE\ANTIGRAVITY\AI AGENTS\27-koreorchestrate-enterprise-agent"
```

### Step 2 — Create Isolated Environment (first time only)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
# if blocked: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### Step 3 — Install Dependencies
```powershell
pip install -r requirements.txt
# verify:
pip list
```

### Step 4 — Configure Environment
```powershell
copy .env.example .env
notepad .env
```
Fill per table:

| Variable | Required | Notes |
|---|---|---|
| None for offline demo | No | Runs without keys |

> **Never commit `.env`**. It is git-ignored and per-machine.

### Step 5 — Run Offline Demo (no key needed)
```powershell
python orchestration_bridge.py
```
**Expected:** JSON or table with mock results printed to console (see “Usage Examples” below). No external calls made.

### Step 6 — Run Live Mode (optional, needs key)
```powershell
# after adding key to .env:
python orchestration_bridge.py        # or: python orchestration_bridge.py --live
# For webhook services on port 8075:
# uvicorn orchestration_bridge:app --port 8075
# then test:
# curl.exe -X POST http://localhost:8075/webhook -H "Content-Type: application/json" -d '{"test": 1}'
```

### Step 7 — Verify
```powershell
python -m py_compile orchestration_bridge.py
# should print nothing = success
```

## Configuration

- **Primary config:** `kore_agent_definition.json` — intents, queues, SLA tables, or workflow nodes. Edit and restart; no rebuild.
- **Env file:** `.env` (from `.env.example`) — live keys only. Offline ignores missing keys and uses `MOCK` data in `orchestration_bridge.py`.
- **Requirements:** `requirements.txt` — pinned minimal deps; stdlib-only folders use a comment stub.

## Usage Examples

### Example 1 — Offline Demo (instant)
```powershell
python orchestration_bridge.py
# -> {"status":"offline demo","product":"KoreOrchestrate"}
```

### Example 2 — Live Call (after .env)
```powershell
python orchestration_bridge.py --live
# -> live Kore.ai API response with real data
```

### Example 3 — As Webhook (if FastAPI service)
```powershell
uvicorn orchestration_bridge:app --port 8075
curl.exe -X POST http://localhost:8075/webhook -H "Content-Type: application/json" -d '{"message":"hello"}'
```

## How It Works

1. **Config load:** `orchestration_bridge.py` reads `kore_agent_definition.json` at startup (policies, prompts, routing tables).
2. **Input ingest:** CLI args or webhook JSON (`/webhook` / `/events`).
3. **Branch:** If env key present → live Kore.ai HTTP call; else → deterministic mock.
4. **Output:** Structured JSON + console summary; webhook returns JSON to platform.

## Customization for Your Business

- **Add intents/queues:** Edit `kore_agent_definition.json` — add rows; scorer auto-picks them.
- **Connect your systems:** Replace `MOCK` dict in `orchestration_bridge.py` with your API (CRM/ERP/dialer) — contract unchanged.
- **Language:** Add Hinglish variants in config keyword lists; templates already support en/hi.
- **Scale:** Run behind `uvicorn --workers 4` or Docker; stateless so horizontal.

## Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| `ModuleNotFoundError` | venv not activated or deps not installed | Activate `.venv` and `pip install -r requirements.txt` |
| `401 / invalid_api_key` | Wrong or expired key in `.env` | Re-copy from Kore.ai dashboard; no quotes/spaces |
| `port already in use` | Another agent on same port (8075) | Change `--port` or stop other service |
| Offline demo shows MOCK | No key in `.env` (expected) | Add key and rerun for live |
| `Activate.ps1 cannot be loaded` | PowerShell policy | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |

## What’s Included

- Bridge/runtime: `orchestration_bridge.py` (`1498 bytes`)
- Config: `kore_agent_definition.json`
- Env template: `.env.example` + dependency list `requirements.txt`
- This README (client-facing sales sheet) + 1 customization session

---

*Offline first, live when ready — KoreOrchestrate on Kore.ai with India-ready defaults.*

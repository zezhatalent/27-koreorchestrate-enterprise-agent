# KoreOrchestrate — Enterprise Claims Agent
### Built on Kore.ai Platform (implementation package)

**Category:** Enterprise Conversational AI | **Deployment:** Kore.ai Cloud + Your Service | **Sector:** Insurance, BFSI, Telecom enterprises

---

## Overview

KoreOrchestrate packages a **Kore.ai** claims-status agent: a bot definition (intents,
entities, dialog tasks) plus a working orchestration service that performs slot
filling (policy number validation), queries your claims system, and returns natural
answers — the exact pattern Kore's Dialog Task webhooks consume.

## Key Features

- Bot definition JSON ready to recreate in Kore Builder
- Slot-filling with Indian policy-number format validation (`AB12345678`)
- Orchestration bridge exposing `/kore-webhook` dialog-task contract
- Health endpoint for platform monitoring

## Business Value

| Metric | Impact |
|--------|--------|
| Claim status calls | Deflected from call center entirely |
| Data accuracy | System-of-record answers, not agent memory |
| Compliance | Validated entity capture before lookup |

## How It Works

```
User ──► Kore Bot ──► Dialog Task ──► Webhook (this service)
     ◄── Answer ◄── Claims Mock/API ◄── policy_number validated
```

## Technical Requirements

- Kore.ai account (client-provided)
- Python 3.10+ host reachable by Kore

## Installation & Setup — Step by Step

```powershell
cd 27-koreorchestrate-enterprise-agent
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn orchestration_bridge:app --port 8075
# test a full dialog task round:
curl.exe -X POST http://localhost:8075/kore-webhook -H "Content-Type: application/json" -d "{\"intent\":\"check_claim_status\",\"slots\":{\"policy_number\":\"AB12345678\"}}"
```

In Kore Builder: create intent `check_claim_status`, add entity `policy_number`,
add a Service node calling this webhook, render `message` to the user.

## Customization for Your Business

- Replace `CLAIMS` mock with your core-insurance API
- Add intents: premium due, policy document download, nominee update
- Add Hindi prompt variants per node

## What's Included

- Bot definition (`kore_agent_definition.json` equivalent in config) + bridge service
- Documentation and 1 customization session

---

*Enterprise governance stays on Kore.ai; business logic stays yours.*

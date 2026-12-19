<div align="center">
  <img src="https://nexoratecnologia.com/images/Nexora%20(5)%201%20(1).png" alt="Nexora Tecnologia" width="160"/>
  <h1>Nexora n8n Blueprints</h1>
  <p><strong>Blueprints for autonomous B2B agents on n8n — qualification, scheduling and lead enrichment.</strong></p>

  [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
  [![Sanitize](https://github.com/srdanielalmeida/nexora-n8n-blueprints/actions/workflows/sanitize.yml/badge.svg)](https://github.com/srdanielalmeida/nexora-n8n-blueprints/actions/workflows/sanitize.yml)
</div>

## What this is

A catalog of [n8n](https://n8n.io) workflow blueprints maintained by [Nexora Tecnologia](https://nexoratecnologia.com) for **agent-style automation**: workflows that read an inbound message, reason over it with an LLM, qualify the lead and hand off to a human only when it matters.

Every blueprint ships with: a use-case description, trigger, required nodes, credentials list, difficulty rating and a Mermaid diagram of the flow.

## Catalog

| # | Blueprint | Use case | Trigger | Credentials needed | Difficulty | Status |
|---|---|---|---|---|---|---|
| 1 | **Autonomous SDR (WhatsApp)** | Qualify inbound leads in conversation and escalate at a target score | Webhook (WhatsApp provider) | OpenAI, WhatsApp gateway (Evolution API / Baileys), Google Sheets or CRM | Advanced | Spec published · workflow JSON pending |
| 2 | **Smart scheduling** | Read intent from chat, propose free slots, create the event and send the Meet link | Webhook / chat message | OpenAI, Google Calendar | Intermediate | Design |
| 3 | **B2B lead enrichment** | Resolve job title, company size and industry from a corporate e-mail before CRM sync | Webhook (form submit) | Apollo.io / Clearbit, HubSpot or Pipedrive | Intermediate | Design |

> **Honest status:** the repository currently contains the documentation for blueprint 1 (`docs/SDR_AUTONOMO.md`); the importable JSON files are being sanitized and published one at a time. Rows marked *Design* describe the target architecture, not shipped files. The sanitization gate below runs on every workflow that lands in `blueprints/`.

## Flow designs

### 1 · Autonomous SDR

```mermaid
flowchart LR
    A["Webhook<br/>incoming WhatsApp message"] --> B["Load conversation<br/>history + lead record"]
    B --> C["LLM node<br/>qualification rubric"]
    C --> D{"Score ≥ threshold?"}
    D -- "yes" --> E["Notify human closer<br/>+ summary"]
    D -- "no" --> F["Send next qualifying<br/>question"]
    E --> G["Update CRM / Sheet"]
    F --> G
```

### 2 · Smart scheduling

```mermaid
flowchart LR
    A["Chat message"] --> B["LLM: extract intent<br/>and preferred window"]
    B --> C["Google Calendar<br/>list free slots"]
    C --> D["Propose slots"]
    D --> E{"Lead confirms?"}
    E -- "yes" --> F["Create event<br/>+ Meet link"]
    E -- "no" --> D
```

### 3 · Lead enrichment

```mermaid
flowchart LR
    A["Webhook<br/>form submit"] --> B["Enrichment API<br/>title, size, industry"]
    B --> C{"Match found?"}
    C -- "yes" --> D["Upsert CRM contact<br/>enriched"]
    C -- "no" --> E["Upsert CRM contact<br/>raw + flag"]
```

## 5-minute quickstart

1. Copy `.env.example` to `.env` and fill the values your n8n instance needs (or create them as n8n credentials in the UI).
2. In n8n: **Workflows → Import from file** → choose a file from `blueprints/`.
3. Open each node that shows a credential warning and select **your own** credential.
4. Replace placeholders (`REPLACE_ME_*`, `https://example.com/...`) with your values.
5. Activate the workflow and send a test request to the **test** webhook URL shown in the Webhook node.

## Security & sanitization guarantee

Blueprints in this repository contain **placeholders only**. This is enforced, not promised:

- [`tools/check_blueprints.py`](tools/check_blueprints.py) runs in CI on every push/PR touching `blueprints/`.
- It fails the build on: API keys/tokens (`sk-…`, `ghp_…`, `AIza…`, `AKIA…`, `Bearer …`), non-placeholder credential IDs, real webhook paths, IPv4 addresses, phone numbers, e-mail addresses (other than `example.*`) and non-allow-listed hostnames.
- It also fails on empty or non-importable workflow files (a valid blueprint needs `name` and a non-empty `nodes` list).

If you ever spot something that slipped through, report it privately (see [SECURITY.md](SECURITY.md)).

## Contributing a blueprint

Community blueprints are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). Open an issue first with the use case, then submit a PR that includes the JSON, a docs page and a Mermaid diagram.

## Need this built for your company?

Nexora designs and operates agent systems (RAG, autonomous agents, GEO) for B2B teams: [nexoratecnologia.com](https://nexoratecnologia.com).

## License

[MIT](LICENSE)

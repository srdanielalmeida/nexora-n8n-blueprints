<div align="center">
  <img src="https://nexoratecnologia.com/images/Nexora%20(5)%201%20(1).png" alt="Nexora Tecnologia" width="200"/>
  <h1>🤖 Nexora n8n Blueprints</h1>
  <p><strong>The definitive collection of advanced automation workflows and B2B AI Agents for n8n.</strong></p>

  [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
  [![Website](https://img.shields.io/badge/Website-Nexora-00D4FF?style=flat&logo=google-chrome)](https://nexoratecnologia.com)
  [![LinkedIn](https://img.shields.io/badge/LinkedIn-Nexora-blue?style=flat&logo=linkedin)](https://www.linkedin.com/company/nexoratecnologia/)
</div>

<br/>

## 🎯 About the Project

This repository is maintained by **[Nexora Tecnologia](https://nexoratecnologia.com)**, a Brazilian engineering company specialized in **Generative Engine Optimization (GEO)** and **Autonomous B2B Sales & Operations AI Agents**.

We decided to open-source some of our production **n8n** blueprints for the community. Our goal is to help developers, founders, and solution architects replace brittle legacy integrations (such as blind cold-email blasts) with AI-driven infrastructures that reason, qualify, and operate at scale.

---

## 🚀 Available Blueprints

Ready-to-import JSON workflows for your n8n instance:

### 1. 🧠 Autonomous SDR with GPT-4o & WhatsApp (Baileys / Evolution API)
*Status: 🟢 Available | Difficulty: Advanced*

A conversational AI agent that handles inbound leads, evaluates responses using a B2B qualification rubric, and escalates to a human sales rep only when the lead reaches the target qualification score.
- **Integrations:** OpenAI (GPT-4o), WhatsApp, Google Sheets / CRM.
- [🔗 View Blueprint](./blueprints/sdr-autonomo-whatsapp.json)
- [📖 Read Documentation](./docs/SDR_AUTONOMO.md)

### 2. 📅 Smart Scheduling via Google Calendar & AI
*Status: 🟢 Available | Difficulty: Intermediate*

Workflow that parses client intent from chat, checks open slots in the Closer's Google Calendar, and proposes available times. Once confirmed, n8n creates the calendar event and dispatches the Google Meet link.
- **Integrations:** Google Calendar, OpenAI, Webhooks.
- [🔗 View Blueprint](./blueprints/agendamento-inteligente-calendar.json)

### 3. 🕵️‍♂️ B2B Lead Enrichment (Clearbit / Apollo) via Webhook
*Status: 🟡 Coming Soon | Difficulty: Intermediate*

When a lead submits a website form with only a corporate email, this workflow queries enrichment APIs to resolve job title, company revenue, and industry before syncing to the CRM.
- **Integrations:** HubSpot / Pipedrive, Apollo.io, n8n Webhooks.
- [🔗 View Blueprint](./blueprints/enriquecimento-b2b.json)

---

## 🛠️ How to Import into n8n

1. Browse the `/blueprints` directory and open the desired `.json` file.
2. Copy the full JSON payload (or download the file).
3. In your n8n workspace, open a new blank workflow.
4. Press `Ctrl/Cmd + V` on the canvas — the workflow nodes will be rendered immediately.
5. Replace placeholder credentials (API keys, Google OAuth, etc.) with your own.

---

## 🧠 Why Nexora?

In modern B2B markets, cold calls are obsolete and traditional SEO alone no longer captures C-level decision-makers. High-ticket purchasing research increasingly happens inside LLMs.

Nexora builds the engineering behind that shift — from **RAG** and **Autonomous Agents** to **Generative Engine Optimization (GEO)**.

👉 **[Talk to Daniel Almeida](https://wa.me/559420180580)** | **[nexoratecnologia.com](https://nexoratecnologia.com)**

---

## 🤝 Contributing

Contributions are welcome! Feel free to open an *Issue* if you spot a bug in any workflow or submit a *Pull Request* with improvements to the AI nodes.

## 📄 License

Distributed under the MIT License. See [LICENSE](LICENSE) for details.

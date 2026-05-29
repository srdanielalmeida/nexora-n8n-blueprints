<div align="center">
  <img src="https://nexoratecnologia.com/images/Nexora%20(5)%201%20(1).png" alt="Nexora Tecnologia" width="200"/>
  <h1>🤖 Nexora n8n Blueprints</h1>
  <p><strong>A coleção definitiva de fluxos avançados de automação e Agentes de IA B2B para o n8n.</strong></p>
  
  [![Website](https://img.shields.io/badge/Website-Nexora-00D4FF?style=flat&logo=google-chrome)](https://nexoratecnologia.com)
  [![LinkedIn](https://img.shields.io/badge/LinkedIn-Nexora-blue?style=flat&logo=linkedin)](https://www.linkedin.com/company/nexoratecnologia/)
</div>

<br/>

## 🎯 Sobre o Projeto

Este repositório é mantido pela **[Nexora Tecnologia](https://nexoratecnologia.com)**, a 1ª empresa no Brasil especializada em **Generative Engine Optimization (GEO)** e **Agentes Autônomos de Vendas B2B**.

Decidimos abrir o código de alguns dos nossos melhores *blueprints* do **n8n** para a comunidade. Nosso objetivo é ajudar desenvolvedores, founders e arquitetos de soluções a substituírem integrações analógicas (como o disparo cego de cold emails) por infraestruturas de Inteligência Artificial que raciocinam, qualificam e operam em escala.

---

## 🚀 Blueprints Disponíveis

Aqui você encontrará fluxos JSON prontos para importar diretamente no seu n8n.

### 1. 🧠 SDR Autônomo com GPT-4o e WhatsApp (Baileys/Evolution API)
*Status: 🟢 Disponível | Dificuldade: Avançada*

Um agente conversacional que atende leads recebidos, analisa as respostas com base em um prompt de qualificação B2B, e só aciona o vendedor (humano) quando o lead atinge o *Score* ideal.
- **Integrações:** OpenAI (GPT-4o), WhatsApp, Google Sheets / CRM.
- [🔗 Ver Blueprint](./blueprints/sdr-autonomo-whatsapp.json)
- [📖 Ler Documentação](./docs/SDR_AUTONOMO.md)

### 2. 📅 Agendamento Inteligente via Google Calendar e IA
*Status: 🟢 Disponível | Dificuldade: Intermediária*

Fluxo que lê a intenção do cliente no chat, verifica os *slots* vazios na agenda do Closer de vendas (Google Calendar) e propõe horários. Se o cliente aceitar, o n8n cria o evento e envia o link do Meet.
- **Integrações:** Google Calendar, OpenAI, Webhooks.
- [🔗 Ver Blueprint](./blueprints/agendamento-inteligente-calendar.json)

### 3. 🕵️‍♂️ Enriquecimento de Leads B2B (Clearbit/Apollo) via Webhook
*Status: 🟡 Em Breve | Dificuldade: Intermediária*

Quando um lead preenche o formulário do site apenas com o email corporativo, este fluxo usa APIs de enriquecimento para descobrir Cargo, Faturamento da Empresa e Setor antes de jogar no CRM.
- **Integrações:** HubSpot/Pipedrive, Apollo.io, n8n Webhooks.
- [🔗 Ver Blueprint](./blueprints/enriquecimento-b2b.json)

---

## 🛠️ Como Importar no n8n

1. Navegue até a pasta `/blueprints` e abra o arquivo `.json` desejado.
2. Copie todo o conteúdo JSON (ou baixe o arquivo).
3. No seu n8n, abra um novo workflow em branco.
4. Pressione `Ctrl/Cmd + V` (Colar) na tela do n8n. O fluxo será desenhado instantaneamente.
5. Substitua as Credenciais (API Keys, Contas do Google, etc) pelos seus próprios acessos.

---

## 🧠 Por que a Nexora?

No mercado corporativo atual, as cold calls estão mortas e o SEO tradicional não atrai mais decisores C-Level. As decisões de compra de alto ticket acontecem silenciosamente dentro de LLMs. 

A Nexora cria a engenharia por trás disso. Se a sua empresa precisa de uma arquitetura de IA agressiva (RAG, Agentes Autônomos, Programmatic SEO) que você não tem tempo para construir sozinho com estes blueprints, **nós fazemos isso por você**.

👉 **[Fale com nosso Especialista (Daniel Almeida)](https://wa.me/559420180580)**

---

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para abrir uma *Issue* se encontrar bugs em algum fluxo ou fazer um *Pull Request* sugerindo melhorias nos *nodes* de IA.

## 📄 Licença

Distribuído sob a licença MIT. Veja `LICENSE` para mais informações.

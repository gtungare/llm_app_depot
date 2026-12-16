# LLM App Depot

A growing collection of LLM apps and AI agents — a couple of new projects every week.
Every project is self-contained: its own README, dependencies and `.env.example`.

## Categories

| Folder | What's inside |
|---|---|
| [starter_ai_agents](starter_ai_agents/) | Beginner-friendly, single-purpose agents |
| [advanced_ai_agents](advanced_ai_agents/) | Multi-step, multi-agent and tool-heavy systems |
| [advanced_llm_apps](advanced_llm_apps/) | Full LLM applications: chat, memory, fine-tuning, evals |
| [rag_tutorials](rag_tutorials/) | Retrieval-Augmented Generation patterns |
| [mcp_ai_agents](mcp_ai_agents/) | Model Context Protocol servers, clients and agents |
| [voice_ai_agents](voice_ai_agents/) | Speech-in / speech-out agents |
| [generative_ui_agents](generative_ui_agents/) | Agents that generate or drive UIs |
| [always_on_agents](always_on_agents/) | Scheduled, event-driven, long-running agents |
| [agent_skills](agent_skills/) | Reusable skills, tools and prompts |
| [ai_agent_framework_crash_course](ai_agent_framework_crash_course/) | Framework crash courses |
| [plugins](plugins/) | Plugins and extensions |

Screenshots and demo GIFs live in [docs/gallery](docs/gallery/).

## Adding a new project

```bash
python scripts/new_project.py <category> <project_name> "One-line description"
# e.g.
python scripts/new_project.py rag_tutorials pdf_chat_rag "Chat with your PDFs using a local vector store"
```

This copies [`_template/`](_template/) into the category and adds a row to the category's README.

## Running a project

```bash
cd <category>/<project_name>
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env   # then add your API keys
python <project_name>.py
```

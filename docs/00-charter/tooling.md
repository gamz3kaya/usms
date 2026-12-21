# Tooling Contract

Principle from the course handout: **one tool per concern**. Adding a new tool requires an
ADR in [02-specs/decisions](../02-specs/decisions/).

| Concern | Tool | Decision |
|---|---|---|
| Version control and dossier | Git + GitHub (one repository) | Course handout |
| Board (backlog, sprint, Kanban) | [GitHub Projects](https://github.com/users/gamz3kaya/projects/1) + GitHub Issues | [ADR-002](../02-specs/decisions/ADR-002-board-tool.md) |
| Specification | Plain Markdown in `docs/02-specs/` | Course handout |
| Diagrams | PlantUML (use case) and Mermaid (ER, Gantt, architecture) | Text-based diagrams live in the repo and are versioned with it |
| UI design | Directly in HTML/CSS (Figma not used, see CP-002) | [ADR-001](../02-specs/decisions/ADR-001-tech-stack.md) |
| Application stack | HTML/CSS/JS, Python + Django, MySQL | [ADR-001](../02-specs/decisions/ADR-001-tech-stack.md) |
| AI assistant | Claude (Anthropic) | Logged in [07-ai](../07-ai/ai-usage-log.md) |
| Communication with the client | University e-mail | — |

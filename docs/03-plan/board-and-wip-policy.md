# Board and WIP Policy (Kanban)

**Tool:** GitHub Projects (see [ADR-002](../02-specs/decisions/ADR-002-board-tool.md)).
The GitHub board is still to be opened; until then the snapshots below are the board.

## Columns

| Column | Meaning | Entry rule | WIP limit |
|---|---|---|---|
| Backlog | Ordered Product Backlog | Item has an ID and a priority | — |
| Ready | Selected for the current sprint | Item has acceptance criteria and an estimate | — |
| In progress | Being worked on | I actively work on it this week | **2** |
| Review / Verify | Checking acceptance criteria and tests | Work finished, waiting for verification | **2** |
| Done | Meets the Definition of Done | All DoD points are true | — |

## Why a WIP limit of 2 for one person?

Working on many items at once means nothing gets finished before the weekly consultation.
With a limit of 2, I must finish (or explicitly block) an item before starting a new one.
This keeps the flow visible and makes the weekly report honest.

## Flow metrics I track

- **Throughput:** number of items moved to Done per week (in the weekly report).
- **Cycle time:** days from "In progress" to "Done" for each item.
- **Blocked items:** marked with the label `blocked` and the reason.

## Board snapshot — 2026-12-07

| Backlog | Ready | In progress | Review | Done |
|---|---|---|---|---|
| PB11–PB16 | PB04, PB05, PB06 | — | PB01, PB02, PB03 | — |

## Board snapshot - 2026-12-15

| Backlog | Ready | In progress | Review | Done |
|---|---|---|---|---|
| PB11-PB16 | PB07-PB10 | - | PB01-PB06 | - |

Review is over its WIP limit of 2, because all six items wait for the lecturer's feedback.

## Board snapshot - 2026-12-16

| Backlog | Ready | In progress | Review | Done |
|---|---|---|---|---|
| PB14-PB16 | PB11-PB13 | - | PB01-PB10 | - |

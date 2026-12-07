# Risk Register

Process: **identify → assess (probability × impact) → respond (avoid, mitigate, transfer,
accept) → monitor.** Scale 1–3 for probability (P) and impact (I); score = P × I.

| ID | Risk | P | I | Score | Response | Action | Owner |
|---|---|---|---|---|---|---|---|
| R1 | Unclear requirements and deadline (instructions come only as announcements) | 3 | 3 | **9** | Mitigate | E-mail the lecturer with questions; record every assumption in the weekly report | PO |
| R2 | One person has to do all the work (solo project) | 3 | 2 | **6** | Mitigate | Small sprints, WIP limit 2, code is optional and cut first | SM |
| R3 | Travel and holidays (Dec 7–13, Christmas) reduce available time | 3 | 2 | **6** | Accept + plan | Lower capacity planned for S0 and S1 | SM |
| R4 | Not enough Django experience | 2 | 2 | 4 | Mitigate | Use the Django admin and built-in auth; prototype early in S1 | Dev |
| R5 | Laptop failure / lost files | 1 | 3 | 3 | Transfer | Everything pushed to GitHub after each work session | Dev |
| R6 | Scope grows (too many features) | 2 | 2 | 4 | Avoid | New ideas only via a change proposal; "Could" items stay in "Later" | PO |
| R7 | Personal data exposure in the demo | 1 | 3 | 3 | Avoid | Only fake test data in the prototype | Dev |
| R8 | AI-generated content is wrong or not understood | 2 | 2 | 4 | Mitigate | Every AI output is reviewed and logged in [07-ai](../07-ai/ai-usage-log.md) | Dev |

## Monitoring

The top three risks are reviewed in every weekly report.

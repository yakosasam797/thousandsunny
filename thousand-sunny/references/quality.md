# Quality gates — evidence, not ceremonial approvals

Use only applicable gates, mark each PASS / FAIL / NOT RUN / N/A with evidence or reason. Critical failures block readiness. An unavailable capability is NOT RUN, never PASS. A design-only review cannot certify implementation.

| Gate | Owner | Required evidence where applicable |
|---|---|---|
| Outcome and scope | Luffy, Nami | Acceptance criteria and comparison to Roger's request |
| Evidence | Robin | Source links, dates, observed vs inferred facts |
| Visual & brand | Zoro | Reference + matched viewport render; typography, spacing, tokens, icons, responsive |
| Functional UX | Sanji | Task state matrix, keyboard/focus, error/empty/loading/success and permissions |
| Alternative considered | Franky | Distinct option or reason reuse is preferable |
| Fidelity | Usopp | Render evidence for actual UI; describe discrepancies and fix/recheck |
| Engineering | Chopper | Diff review, appropriate build/types/lint/test, security and integrity checks |
| Independent user review | Brook | Reproducible tasks and evidence, including realistic negative paths |
| Business & delivery | Jinbe | Scope, dependencies, unresolved risks, handoff and archive verification |

## Brook's repro protocol
Use an authorized non-production test environment. As user, attempt priority tasks and edge cases without reading implementation to bias the first pass. Capture route, environment, role, viewport, setup and dummy data. Reproduce the finding before marking confirmed; if intermittent, label and record observations. Document expected vs actual behavior, numbered steps, severity (blocker/high/medium/low), evidence paths, suspected cause only as hypothesis, owner and retest status. For static visual defects a screenshot is sufficient; for interactions capture before/action/after or video when available. Check browser errors/network as relevant. Code-based review is a separate Chopper pass. After fix, rerun failing scenario and neighboring regression checks. No real human usability study claims from simulated testing.

## Finish
Run a final crew council against the exact delivered version. Recheck any gate invalidated by a later change. If acceptance blocked, clearly name the blocker and next action. Do not declare production-ready on static inspection alone. Archive factual findings and avoid duplicating already-open issues.

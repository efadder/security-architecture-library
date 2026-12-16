# Security Architecture Library

Reference designs, trust boundaries and decision records for identity, cloud workloads and AI agents.

**Design review** · Where is trust established, where is access enforced and how can a team recover from a bad change?

| Design | Key trade-off | Evidence |
|---|---|---|
| [01 · Privileged identity](identity.md) | Short-lived access vs incident response time | Approval, activation and sign-in records |
| [02 · Private workload](workload.md) | Network isolation vs operational complexity | Identity grants, DNS resolution and dependency traces |
| [03 · AI tool broker](agent.md) | Human oversight vs automation speed | Tool decisions and independent approvals |

Each design includes a Mermaid diagram, an architecture decision record, failure scenarios and a rollback plan. These are conceptual patterns for design workshops. They do not deploy infrastructure.

## How to run a review

1. Have the service owner draw the actual data flow and label regulated data.
2. Have an independent reviewer identify the first component that must reject an unauthorized request.
3. Walk through a degraded dependency and a revoked identity. Specify which service can still operate safely.
4. Capture the decision with [the ADR template](adr-template.md). Assign a named owner and a reassessment trigger.

[Explore all ten projects](PORTFOLIO.md)

---
[João Melo](https://github.com/efadder) · [Security portfolio](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)

# ADR-01 · Time-bound privileged access

**Status** · Proposed for a fictional operations team. Scope covers human administrators. Service identities need a separate lifecycle.

```mermaid
flowchart TD
  A["Managed admin workstation"] --> B["Entra sign-in and policy evaluation"]
  B --> C{"Access conditions met?"}
  C -->|No| D["Deny and record"]
  C -->|Yes| E["PIM activation request"]
  E --> F{"Approval and time window valid?"}
  F -->|No| D
  F -->|Yes| G["Scoped role on target"]
  G --> H["Administrative audit log"]
  D --> H
```

**Context** · Permanent operational privileges increase the duration of exposure. Removing every standing path without testing recovery can also create an outage.

**Decision** · Separate ordinary work and privileged administration. Use eligible roles with activation criteria suited to the role. Evaluate proposed policies in report-only mode before a staged rollout. Maintain monitored emergency access with independently tested recovery. This drawing is a conceptual control sequence. Policy evaluation may occur again at activation and resource access.

**Alternative** · Permanent assignment simplifies on-call work but requires stronger continuous oversight. Record any exception with a compensating control and deadline.

| Failure | Validation | Response |
|---|---|---|
| Approver unavailable | Exercise after-hours escalation | Use the documented alternate approval path |
| Activation expired | Verify effective access with a fresh session | Investigate retained grants and session behavior |
| Policy blocks support | Check pilot and recovery evidence | Use authorized recovery to restore the previous policy revision |

**Owner** · Identity engineering. Revisit after role redesign, emergency access use or provider changes.

[Related evidence review](https://github.com/efadder/entra-id-security-toolkit)

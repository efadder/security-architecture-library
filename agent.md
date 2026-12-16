# ADR-03 · Human-reviewed tool execution

**Status** · Proposed for a support assistant. Retrieved documents and model output are untrusted inputs.

```mermaid
flowchart TD
  U["Authenticated user"] --> A["Application"]
  A --> R["Retrieval with user scope"]
  R --> M["Model drafts a proposal"]
  M --> P["Tool broker validates request"]
  A -->|Trusted context| P
  P --> Q{"Policy decision"}
  Q -->|Deny| X["Stop"]
  Q -->|Read only| T["Scoped tool adapter"]
  Q -->|External delivery| H["Independent human review"]
  H --> V{"Payload, recipient and approval valid?"}
  V -->|No| X
  V -->|Yes| T
  X --> L["Minimal audit event"]
  T --> L
```

**Decision** · The application provides trusted identity and scope. The model proposes an action without access to delivery credentials. The broker checks authorization and isolates tools. Validate a single-use approval against the exact request and current permission immediately before sending.

**Alternative** · An assistant limited to private drafts removes delivery capability entirely and is the preferred fallback for a pilot.

**Validation** · Substitute a different fictional recipient after approval. Expect rejection. Reuse an expired decision. Expect rejection. Inspect evidence to ensure no prompt, customer text or secret was logged.

**Failure response** · If the policy service or approval store is unavailable, suspend external actions and route the request to manual handling. Revoke connector access for a suspected disclosure and engage incident response.

**Owner** · AI platform and customer support. Review after changing the model, tools or retrieval scope.

[Related policy examples](https://github.com/efadder/ai-security-governance)

# ADR-02 · Private storage for a reporting application

**Status** · Proposed. Data includes internal reports. Only the reporting service needs read access to the published container.

```mermaid
flowchart TD
  U["Authenticated employee"] --> I["Application gateway"]
  subgraph W["Workload network"]
    I --> A["Reporting application"]
    A --> D["Private DNS resolution"]
    A --> P["Storage private endpoint"]
  end
  A -->|Request token| M["Managed identity"]
  P --> S["Storage data authorization"]
  S --> R["Reports container"]
  A --> L["Restricted telemetry"]
  S --> L
```

**Decision** · Authorize each employee in the application before accessing a report. Give the managed identity a data reader role scoped to the container. The application obtains its token from the identity platform and presents it to storage. A private endpoint restricts the network path. Authorization still happens at the service.

**Trade-off** · Private DNS, routing and endpoint lifecycle add dependencies. A public endpoint with selected networks can simplify connectivity but needs separate risk review.

## Rollout and verification

1. Inventory approved clients, names and dependencies. Preserve the last known working configuration.
2. In staging, verify private DNS resolves from the application and a known report can be read. Verify a different container and write operation remain unavailable.
3. Validate the same report is denied to an unauthorized employee even though the service can read it.
4. After approved clients migrate, restrict public network access and repeat reachability checks from permitted and disallowed paths.

**Failure response** · If DNS or token acquisition fails, return a controlled unavailable response. Restore the approved routing or application revision and re-run the positive and negative tests. Do not silently widen storage permissions.

**Owner** · Cloud platform with the reporting service owner. Revisit when a new consumer needs access.

[Related snapshot review](https://github.com/efadder/azure-security-assessment)

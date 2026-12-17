# Security engineering experiments · João Melo

[GitHub profile](https://github.com/efadder) · [Offline portfolio](portfolio.html)

Each project changes one part of a synthetic scenario and compares the resulting decisions. Project links lead to the comparison tables. Each row links to a Portuguese walkthrough and the original machine-readable report.

## Public projects

Start with the impact table in each project or follow its **Guia PT-BR** for a hands-on walkthrough.

| Project | What to test | Run it |
|---|---|---|
| [AI Agent Security Gateway](https://github.com/efadder/ai-security-governance#impact-and-retest) | Change a draft, revoke an approval or replay a ticket. | [Guia PT-BR](https://github.com/efadder/ai-security-governance/blob/main/GUIA.md) · [Data](https://github.com/efadder/ai-security-governance/blob/main/examples/result.json) |
| [Cloud Security Posture Management](https://github.com/efadder/azure-security-assessment#impact-and-retest) | Compare two Azure inventories and separate drift from missing evidence. | [Guia PT-BR](https://github.com/efadder/azure-security-assessment/blob/main/GUIA.md) · [Data](https://github.com/efadder/azure-security-assessment/blob/main/examples/result.json) |
| [Identity Security Intelligence](https://github.com/efadder/entra-id-security-toolkit#impact-and-retest) | Separate active conflicts from roles that require activation. | [Guia PT-BR](https://github.com/efadder/entra-id-security-toolkit/blob/main/GUIA.md) · [Data](https://github.com/efadder/entra-id-security-toolkit/blob/main/examples/result.json) |
| [Application Security Orchestrator](https://github.com/efadder/secure-code-review#impact-and-retest) | Consolidate overlapping SARIF signals and review expired exceptions. | [Guia PT-BR](https://github.com/efadder/secure-code-review/blob/main/GUIA.md) · [Data](https://github.com/efadder/secure-code-review/blob/main/examples/result.json) |
| [Continuous Cyber Risk Intelligence](https://github.com/efadder/cyber-risk-assessment#impact-and-retest) | Replay risk decisions and enforce independent closure. | [Guia PT-BR](https://github.com/efadder/cyber-risk-assessment/blob/main/GUIA.md) · [Data](https://github.com/efadder/cyber-risk-assessment/blob/main/examples/result.json) |
| [Compliance as Code](https://github.com/efadder/grc-framework-mapping#impact-and-retest) | Evaluate scoped, dated evidence against a policy pack. | [Guia PT-BR](https://github.com/efadder/grc-framework-mapping/blob/main/GUIA.md) · [Data](https://github.com/efadder/grc-framework-mapping/blob/main/examples/result.json) |
| [Software Supply Chain Security](https://github.com/efadder/devsecops-reference-architecture#impact-and-retest) | Reconcile CycloneDX components and test Ed25519 verification. | [Guia PT-BR](https://github.com/efadder/devsecops-reference-architecture/blob/main/GUIA.md) · [Data](https://github.com/efadder/devsecops-reference-architecture/blob/main/examples/result.json) |
| [Detection Engineering Platform](https://github.com/efadder/microsoft-sentinel-detection-library#impact-and-retest) | Compare fixed and sliding windows for the same six cases. | [Guia PT-BR](https://github.com/efadder/microsoft-sentinel-detection-library/blob/main/GUIA.md) · [Data](https://github.com/efadder/microsoft-sentinel-detection-library/blob/main/examples/result.json) |
| [Secure Cloud Landing Zone](https://github.com/efadder/security-architecture-library#impact-and-retest) | Compare identical storage settings under different Terraform actions. | [Guia PT-BR](https://github.com/efadder/security-architecture-library/blob/main/GUIA.md) · [Data](https://github.com/efadder/security-architecture-library/blob/main/examples/result.json) |
| [Cybersecurity Executive Simulator](https://github.com/efadder/cloud-security-dashboard#impact-and-retest) | Compare eight investment options under budget and uncertainty. | [Guia PT-BR](https://github.com/efadder/cloud-security-dashboard/blob/main/GUIA.md) · [Data](https://github.com/efadder/cloud-security-dashboard/blob/main/examples/result.json) |

### Reproduce a result

From any of the ten project roots, run the following with Python 3.11 or later. No cloud account or credentials are needed.

```sh
python run.py --check
python retest.py
python -m unittest discover -v
```

Open `local/retest/index.html` for a before-and-after review. Each report lists the measures, changed evidence, next actions and the people or teams responsible. The accompanying JSON includes both input hashes. Run `python experiment.py` for an additional sensitivity test.

[Downloadable portfolio](https://github.com/efadder/security-architecture-library/blob/main/portfolio.html) · Save the HTML file and open it locally to explore all ten cases and the investment simulator.

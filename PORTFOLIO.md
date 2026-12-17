# Security engineering experiments · João Melo

[GitHub profile](https://github.com/efadder) · [Offline portfolio](portfolio.html)

Each project changes one part of a synthetic scenario and compares the resulting decisions. Project links lead to the comparison tables. The results column contains the original machine-readable reports.

## Public projects

| Project | What to test | Evidence |
|---|---|---|
| [AI Agent Security Gateway](https://github.com/efadder/ai-security-governance#decision-experiment) | Change a draft, revoke an approval or replay a ticket. | [Results](https://github.com/efadder/ai-security-governance/blob/main/examples/result.json) |
| [Cloud Security Posture Management](https://github.com/efadder/azure-security-assessment#decision-experiment) | Compare two Azure inventories and separate drift from missing evidence. | [Results](https://github.com/efadder/azure-security-assessment/blob/main/examples/result.json) |
| [Identity Security Intelligence](https://github.com/efadder/entra-id-security-toolkit#decision-experiment) | Separate active conflicts from roles that require activation. | [Results](https://github.com/efadder/entra-id-security-toolkit/blob/main/examples/result.json) |
| [Application Security Orchestrator](https://github.com/efadder/secure-code-review#decision-experiment) | Consolidate overlapping SARIF signals and review expired exceptions. | [Results](https://github.com/efadder/secure-code-review/blob/main/examples/result.json) |
| [Continuous Cyber Risk Intelligence](https://github.com/efadder/cyber-risk-assessment#decision-experiment) | Replay risk decisions and enforce independent closure. | [Results](https://github.com/efadder/cyber-risk-assessment/blob/main/examples/result.json) |
| [Compliance as Code](https://github.com/efadder/grc-framework-mapping#decision-experiment) | Evaluate scoped, dated evidence against a policy pack. | [Results](https://github.com/efadder/grc-framework-mapping/blob/main/examples/result.json) |
| [Software Supply Chain Security](https://github.com/efadder/devsecops-reference-architecture#decision-experiment) | Reconcile CycloneDX components and test Ed25519 verification. | [Results](https://github.com/efadder/devsecops-reference-architecture/blob/main/examples/result.json) |
| [Detection Engineering Platform](https://github.com/efadder/microsoft-sentinel-detection-library#decision-experiment) | Compare fixed and sliding windows for the same six cases. | [Results](https://github.com/efadder/microsoft-sentinel-detection-library/blob/main/examples/result.json) |
| [Secure Cloud Landing Zone](https://github.com/efadder/security-architecture-library#decision-experiment) | Compare identical storage settings under different Terraform actions. | [Results](https://github.com/efadder/security-architecture-library/blob/main/examples/result.json) |
| [Cybersecurity Executive Simulator](https://github.com/efadder/cloud-security-dashboard#decision-experiment) | Compare eight investment options under budget and uncertainty. | [Results](https://github.com/efadder/cloud-security-dashboard/blob/main/examples/result.json) |

### Reproduce a result

From any of the ten project roots, run the following with Python 3.11 or later. No cloud account or credentials are needed.

```sh
python run.py --check
python experiment.py
python -m unittest discover -v
```

The first command verifies the sample without writing a report. The second prints the comparison table. To filter the decisions locally, run `python run.py` and open `local/index.html`.

[Downloadable portfolio](https://github.com/efadder/security-architecture-library/blob/main/portfolio.html) · Save the HTML file and open it locally to explore all ten cases and the investment simulator.

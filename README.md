# Secure Cloud Landing Zone

**Can a private storage design still produce a risky Terraform change?**

![Sample outcomes](preview.svg)

Inspect a Terraform JSON plan for transport, public access, nested item visibility, shared keys and destructive changes. The companion Azure Terraform template defines seven resources including a network, private endpoint, private DNS zone and zone link.

## Try it offline

Download or clone this repository. From the repository root, run the following with Python 3.11+ using only the standard library. The sample is fictional. No credentials or cloud account are needed.

```sh
python run.py
python -m unittest discover -v
python run.py --benchmark
```

Open `local/index.html` in a browser. Filter by outcome, search the evidence and expand a decision to see its owner and next action. 

[Example input](examples/input.json) · [Machine-readable output](examples/result.json) · [Decision logic](engine.py) · [Edge cases](test_engine.py)

## What the sample shows

| Subject | Decision | Evidence |
|---|---|---|
| azurerm_storage_account.lab | CLEAR | Five storage controls satisfied |
| azurerm_storage_account.drift | HOLD | Storage baseline deviation |
| azurerm_storage_account.unknown | REVIEW | Unresolved planned attributes |
| azurerm_storage_account.replacement | HOLD | Destruction or replacement requires change approval |

**Change one assumption.** Set public_network_access_enabled to false on the drift resource. A replacement still blocks promotion even if all five settings pass.

## Review boundaries

This is a workload slice for Azure public cloud. The checker reads a subset of terraform show -json and never applies a plan. It cannot confirm routing, authorization or DNS reachability. Only Python tests and static JSON assertions were run for this example. Provider validation and deployment remain separate steps. Never publish plans or state.

Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input exits nonzero. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

The submitted fixture produced 4 decisions. The local run passed 6 Python tests on Python 3.12.16. The benchmark measured median 0.0044 ms | p95 0.0222 ms across 51 warm evaluations of this small fixture on one shared Linux worker. Timing excludes I/O, rendering and setup. This is a reproducibility check, not a throughput or production claim.

[Terraform template](infra/main.tf.json) · [Validation and rollback](infra/README.md) · [Architecture decision](workload.md)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)

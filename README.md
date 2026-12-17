# Secure Cloud Landing Zone

**Can a private storage design still produce a risky Terraform change?**

![Sample outcomes](preview.svg)

Inspect a Terraform JSON plan for transport, public access, nested item visibility, shared keys and destructive changes. The companion Azure Terraform template defines seven resources including a network, private endpoint, private DNS zone and zone link.

## Decision experiment

**Can identical storage settings require different approvals?** The five settings stay constant in this synthetic comparison. Replacing an account or removing it from management still requires explicit review, even if its configuration passes every check.

| Plan actions | Control deviations | Decision | Reason |
|---|---|---|---|
| update | 0 | CLEAR | Five storage controls satisfied |
| delete then create | 0 | HOLD | Destruction or replacement requires change approval |
| create then delete | 0 | HOLD | Destruction or replacement requires change approval |
| forget | 0 | HOLD | Removing storage from management requires approval |

Run [experiment.py](experiment.py) to reproduce the table using only the included sample. The [contract tests](test_contract.py) compare its output with this page.

## Try it offline

Download or clone this repository. From the repository root, run the following with Python 3.11+ using only the standard library. The sample is fictional. No credentials or cloud account are needed.

```sh
python run.py --check
python experiment.py
python -m unittest discover -v
python run.py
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

The checker rejects unknown actions, duplicate storage addresses and plans flagged as incomplete or errored. A missing completeness flag is tolerated for the minimal fixture. The example isolates lifecycle actions and does not reproduce a provider plan.

This is a workload slice for Azure public cloud. The checker reads a subset of terraform show -json and never applies a plan. It cannot confirm routing, authorization or DNS reachability. Only Python tests and static JSON assertions were run for this example. Provider validation and deployment remain separate steps. Never publish plans or state.

Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input, a reference mismatch or an I/O error returns 2. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

`python run.py --check` compares the input digest, ordered decisions, owners, evidence, actions and metrics with [the saved report](examples/result.json) and checks [expected statuses](examples/expected.json). It writes no report. A match means the example was reproduced, including any holds. The loader rejects duplicate JSON keys and non-finite numbers.

Use `python run.py --benchmark` to time 51 local evaluations. The timing excludes file access and rendering.

[Terraform template](infra/main.tf.json) · [Validation and rollback](infra/README.md) · [Architecture decision](workload.md)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)

# Secure Cloud Landing Zone

**Can a private storage design still produce a risky Terraform change?**

![Sample outcomes](preview.svg)

Inspect a Terraform JSON plan for transport, public access, nested item visibility, shared keys and destructive changes. The companion Azure Terraform template defines seven resources including a network, private endpoint, private DNS zone and zone link.

[Guia em português](GUIA.md) · [Before](examples/input.json) · [Retest](examples/retest.json) · [Measurement code](impact.py)

## Impact and retest

The follow-up plan removes public network access and resolves the unknown TLS setting. Configuration drift reaches zero, yet one storage account is still scheduled for replacement.

| Measure | Before | Retest |
|---|---|---|
| Accounts with configuration drift | 1 | 0 |
| Accounts with unresolved values | 1 | 0 |
| Destructive or unmanaged changes | 1 | 1 |

**Decision rule.** Review replacement and removal from management separately from configuration. Record the recovery owner before a destructive change.

Run the following from the repository root with Python 3.11 or later. The core demo uses the standard library and synthetic inputs. No sign-in or package installation is needed.

```sh
python run.py --check
python retest.py
python -m unittest discover -v
```

Open `local/retest/index.html` to inspect the differences, owners and next actions. The accompanying `comparison.json` contains both input hashes, the measures, the changed records and the complete second evaluation. Hold and review outcomes can be expected in a successful test.

### Repeat with your own scenario

Pass two sanitized plan JSON objects with `resource_changes`, stable addresses, lifecycle actions and planned attributes. Resolve deferred actions first. Preserve explicit unknown markers. Never place real state, binary plans or credentials in Git.

Copy both samples to a private working directory. Retain the same identifiers and scope, change one assumption and run the command below from this repository. The paths are examples for files in the ignored `local/` directory.

```sh
python retest.py --before local/before.json --after local/after.json --out local/review
```

Address changes appear as a missing and a new subject. Rows match by exact decision subject. A renamed or missing subject requires reconciliation. A changed status alone cannot establish remediation. The command exits 0 after generating a comparison or 2 on an input or execution error. Only consume output from a successful run. Files are replaced individually, so an interrupted run may leave different generations in the folder.

## Decision experiment

**Can identical storage settings require different approvals?** The five settings stay constant in this synthetic comparison. Replacing an account or removing it from management still requires explicit review, even if its configuration passes every check.

| Plan actions | Control deviations | Decision | Reason |
|---|---|---|---|
| update | 0 | CLEAR | Five storage controls satisfied |
| delete then create | 0 | HOLD | Destruction or replacement requires change approval |
| create then delete | 0 | HOLD | Destruction or replacement requires change approval |
| forget | 0 | HOLD | Removing storage from management requires approval |

Run [experiment.py](experiment.py) to reproduce the table using only the included sample. The [contract tests](test_contract.py) compare its output with this page.

## Inspect a single run

```sh
python experiment.py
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

The input limit is 16 MiB per JSON file. Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input, a reference mismatch or an I/O error returns 2. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

`python run.py --check` compares the input digest, ordered decisions, owners, evidence, actions and metrics with [the saved report](examples/result.json) and checks [expected statuses](examples/expected.json). It writes no report. A match means the example was reproduced, including any holds. The loader rejects duplicate JSON keys and non-finite numbers.

Use `python run.py --benchmark` to time 51 local evaluations. The timing excludes file access and rendering.

[Terraform template](infra/main.tf.json) · [Validation and rollback](infra/README.md) · [Architecture decision](workload.md)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)

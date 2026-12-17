"""Examine planned storage changes without executing Terraform or deploying resources."""
from report import decision

BASELINE = {"min_tls_version": "TLS1_2", "https_traffic_only_enabled": True,
            "shared_access_key_enabled": False, "public_network_access_enabled": False,
            "allow_nested_items_to_be_public": False}


def evaluate(data):
    if data.get("complete", True) is not True or data.get("errored", False) is not False:
        raise ValueError("Cannot assess a partial or errored plan")
    if data.get("deferred_changes"):
        raise ValueError("Resolve deferred changes before relying on this plan")
    seen, rows = set(), []
    for item in data["resource_changes"]:
        if item["type"] != "azurerm_storage_account" or item["mode"] != "managed":
            continue
        address = item["address"]
        if not isinstance(address, str) or not address.strip() or address in seen:
            raise ValueError("Expected unique storage addresses")
        seen.add(address)
        change = item["change"]
        actions = change["actions"]
        if actions not in (["create"], ["no-op"], ["update"], ["delete"], ["forget"],
                           ["delete", "create"], ["create", "delete"], ["create", "forget"]):
            raise ValueError("Unsupported storage lifecycle action")
        after = change.get("after") or {}
        unknown = change.get("after_unknown", {})
        if unknown is True:
            unknown = dict.fromkeys(BASELINE, True)
        elif unknown is False:
            unknown = {}
        if not isinstance(unknown, dict) or any(
                type(unknown.get(field, False)) is not bool for field in BASELINE):
            raise ValueError("Expected boolean unknown markers for storage controls")
        missing, drift = [], []
        for field, required in BASELINE.items():
            value = after.get(field)
            if unknown.get(field) or type(value) is not type(required):
                missing.append(field)
            elif value != required:
                drift.append(field)
        if "forget" in actions:
            state, reason = "hold", "Removing storage from management requires approval"
        elif "delete" in actions:
            state, reason = "hold", "Destruction or replacement requires change approval"
        elif drift:
            state, reason = "hold", "Storage baseline deviation"
        elif missing:
            state, reason = "review", "Unresolved planned attributes"
        else:
            state, reason = "clear", "Five storage controls satisfied"
        rows.append(decision(state, item["address"], reason,
                             "Review storage lifecycle, DNS, RBAC and the endpoint connection separately.",
                             "Cloud platform", drift=drift, unknown=missing, changes=change["actions"]))
    if not rows:
        raise ValueError("No managed storage resources in scope")
    return rows

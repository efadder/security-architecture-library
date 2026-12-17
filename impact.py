"""Measures defined for this lab. Inputs are two independent offline evaluations."""


def measures(data, rows):
    return {
        "Accounts with configuration drift": sum(bool(r["metrics"]["drift"]) for r in rows),
        "Accounts with unresolved values": sum(bool(r["metrics"]["unknown"]) for r in rows),
        "Destructive or unmanaged changes": sum(
            bool(set(r["metrics"]["changes"]) & {"delete", "forget"}) for r in rows),
    }


GUIDANCE = (
    "Review replacement and removal from management separately from configuration. Record "
    "the recovery owner before a destructive change."
)

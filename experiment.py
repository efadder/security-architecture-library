"""Can identical storage settings require different approvals?"""
from engine import evaluate
from run import ROOT, parse_input


def compare():
    data = parse_input((ROOT / "examples/input.json").read_bytes())
    account = data["resource_changes"][0]
    for actions in (["update"], ["delete", "create"], ["create", "delete"], ["forget"]):
        change = account["change"] | {"actions": actions}
        row = evaluate({"resource_changes": [account | {"change": change}]})[0]
        yield " then ".join(actions), len(row["metrics"]["drift"]), row["status"].upper(), row["evidence"]


def table():
    lines = ["| Plan actions | Control deviations | Decision | Reason |", "|---|---|---|---|"]
    for row in compare():
        lines.append("| " + " | ".join(map(str, row)) + " |")
    return "\n".join(lines)


if __name__ == "__main__":
    print(table())

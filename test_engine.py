import unittest
from test_contract import example
from engine import evaluate


class Decisions(unittest.TestCase):

    def test_five_controls(self):
        from engine import BASELINE
        for key in BASELINE:
            d = example()
            del d["resource_changes"][0]["change"]["after"][key]
            self.assertEqual(evaluate(d)[0]["status"], "review")

    def test_terraform_contract(self):
        import json
        from pathlib import Path
        from engine import BASELINE
        resources = json.loads(Path("infra/main.tf.json").read_text())["resource"]
        account = resources["azurerm_storage_account"]["lab"]
        self.assertEqual({k: account[k] for k in BASELINE}, BASELINE)
        endpoint = resources["azurerm_private_endpoint"]["lab"]
        self.assertEqual(endpoint["private_service_connection"][0]["subresource_names"], ["blob"])

    def test_unrelated_resources(self):
        with self.assertRaises(ValueError):
            evaluate({"resource_changes":[]})

    def test_forget_requires_review_even_with_good_settings(self):
        d = example()
        d["resource_changes"][0]["change"]["actions"] = ["forget"]
        self.assertEqual(evaluate(d)[0]["status"], "hold")

    def test_unknown_or_missing_action(self):
        for actions in ([], ["unrecognized"], "update"):
            d = example()
            d["resource_changes"][0]["change"]["actions"] = actions
            with self.assertRaises(ValueError):
                evaluate(d)

    def test_incomplete_plan_and_duplicate_address(self):
        d = example()
        for change in ({"complete": False}, {"errored": True},
                       {"resource_changes": d["resource_changes"] * 2}):
            with self.assertRaises(ValueError):
                evaluate(d | change)

    def test_deferred_plan_rejected(self):
        with self.assertRaises(ValueError):
            evaluate(example() | {"deferred_changes": [{"reason": "unknown"}]})

    def test_whole_object_unknown_cannot_clear(self):
        d = example()
        d["resource_changes"][0]["change"]["after_unknown"] = True
        row = evaluate(d)[0]
        self.assertEqual(row["status"], "review")
        self.assertEqual(len(row["metrics"]["unknown"]), 5)

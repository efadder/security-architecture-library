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

"""Regression checks for valid icon JSON and rejected configurations."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from validate_icons import SKILL


class ValidatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.single = json.loads((SKILL / "examples" / "sun.json").read_text(encoding="utf-8"))
        cls.group = json.loads(
            (SKILL / "examples" / "nitelah-sleep.json").read_text(encoding="utf-8")
        )

    def run_validator(self, *paths):
        validator = Path(__file__).with_name("validate_icons.py")
        return subprocess.run(
            [sys.executable, str(validator), *paths],
            capture_output=True,
            text=True,
        )

    def assert_rejected(self, content, message):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            path.write_text(content, encoding="utf-8")
            result = self.run_validator(str(path))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(message, result.stdout)

    def test_repository_examples_pass(self):
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASS skills/instructions/examples/sun.json", result.stdout)
        self.assertIn("PASS skills/instructions/examples/nitelah-sleep.json", result.stdout)

    def test_malformed_json_is_rejected(self):
        self.assert_rejected("{", "FAIL")

    def test_incorrect_scale_type_is_rejected(self):
        single = deepcopy(self.single)
        single["icon"]["scale"] = "0.75"
        self.assert_rejected(json.dumps(single), "$.icon.scale")

    def test_one_member_set_is_rejected(self):
        group = deepcopy(self.group)
        group["icon_set"]["icons"] = group["icon_set"]["icons"][:1]
        self.assert_rejected(json.dumps(group), "$.icon_set.icons")

    def test_shared_field_override_is_rejected(self):
        group = deepcopy(self.group)
        group["icon_set"]["icons"][1]["scale"] = 0.4
        self.assert_rejected(json.dumps(group), "Additional properties")

    def test_duplicate_icon_type_is_rejected(self):
        group = deepcopy(self.group)
        icons = group["icon_set"]["icons"]
        icons[1]["type"] = icons[0]["type"]
        self.assert_rejected(json.dumps(group), "$.icon_set.icons[1].type: duplicate type")


if __name__ == "__main__":
    unittest.main()

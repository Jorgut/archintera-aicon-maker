"""Validate icon JSON and check that each set member works as a single icon."""

import argparse
import json
from pathlib import Path

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError, ValidationError

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "instructions"


def validate_config(config: dict, validator: Draft202012Validator) -> None:
    errors = list(validator.iter_errors(config))
    if errors:
        # The repository schema uses oneOf at the root. Prefer the error
        # from the branch selected by the document's root key.
        error = errors[0]
        if isinstance(config, dict) and len(config) == 1:
            branch = {"icon": 0, "icon_set": 1}.get(next(iter(config)))
            relevant = [item for item in error.context if item.schema_path[0] == branch]
            if relevant:
                error = max(relevant, key=lambda item: len(item.absolute_path))
        raise ValueError(f"{error.json_path}: {error.message}")

    if "icon_set" not in config:
        return

    icon_set = config["icon_set"]
    seen = set()
    for index, icon in enumerate(icon_set["icons"]):
        icon_type = icon["type"]
        if icon_type in seen:
            raise ValueError(f"$.icon_set.icons[{index}].type: duplicate type {icon_type!r}")
        seen.add(icon_type)

        standalone = {"icon": {**icon_set["shared"], **icon}}
        try:
            validator.validate(standalone)
        except ValidationError as error:
            raise ValueError(
                f"$.icon_set.icons[{index}]: standalone icon failed at "
                f"{error.json_path}: {error.message}"
            ) from error


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, help="JSON files to validate")
    args = parser.parse_args()

    files = args.files or sorted((SKILL / "examples").glob("*.json"))
    if not files:
        parser.exit(1, "No icon configurations found.\n")

    schema_path = SKILL / "references" / "icon-config.schema.json"
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
    except (OSError, ValueError, SchemaError) as error:
        parser.exit(1, f"{schema_path}: {error}\n")
    validator = Draft202012Validator(schema)

    failures = 0
    for path in files:
        label = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
        try:
            validate_config(json.loads(path.read_text(encoding="utf-8")), validator)
        except (OSError, ValueError) as error:
            print(f"FAIL {label}: {error}")
            failures += 1
        else:
            print(f"PASS {label}")
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())

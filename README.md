# JSON Icon Maker

Generate reusable JSON configurations for a single icon or a visually consistent icon set. Pass a configuration to an image generator to render the icon. The plugin is named ArchIntera Icon Maker.

- [Skill instructions](skills/instructions/SKILL.md)
- [JSON Schema](skills/instructions/references/icon-config.schema.json)
- [Single sun icon example](skills/instructions/examples/sun.json)
- [NITELAH icon-set example](skills/instructions/examples/nitelah-sleep.json)
- [NITELAH size review and SwiftUI context](docs/nitelah-review.md)

An icon set shares canvas, perspective, lighting, and materials. Each icon defines its own silhouette, palette, and details.

## Validate configurations

```sh
python -m pip install jsonschema==4.26.0
python scripts/validate_icons.py
python scripts/validate_icons.py path/to/my-icons.json
python -m unittest discover -s scripts -v
```

GitHub Actions tests the validator against valid and invalid configurations on pushes and pull requests. The validator checks the schema and examples, rejects duplicate icon types in a set, and validates each member after combining its fields with the shared configuration.

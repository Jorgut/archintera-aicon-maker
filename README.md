# JSON Icon Maker

Generate reusable JSON configurations for a single icon or a visually consistent icon set. Pass a configuration to an image generator to render the icon. The plugin is named ArchIntera Icon Maker.

- [Skill instructions](skills/instructions/SKILL.md)
- [JSON Schema](skills/instructions/references/icon-config.schema.json)
- [Single sun icon example](skills/instructions/examples/sun.json)
- [NITELAH icon-set example](skills/instructions/examples/nitelah-sleep.json)
- [NITELAH preview at 24 and 48 px](docs/nitelah-size-review.png)

An icon set shares canvas, perspective, lighting, and materials. Each icon defines its own silhouette, palette, and details.

## Validate configurations

```sh
python -m pip install jsonschema==4.26.0
python scripts/validate_icons.py
python scripts/validate_icons.py path/to/my-icons.json
```

GitHub Actions runs the validator on pushes and pull requests. The validator checks the schema and examples, rejects duplicate icon types in a set, and validates each member after combining its fields with the shared configuration.

## NITELAH size review

The preview shows three independently rendered PNGs reduced directly to 24 and 48 px. Each size uses the original transparent canvas with Lanczos resampling and appears on light and dark backgrounds.

- The sun and moon retain readable silhouettes at both sizes.
- The sleep mask keeps its outer shape at 24 px. Its embossed eye lines read more clearly at 48 px. The 24 px review relies chiefly on the outline and nose notch.
- The review covers the standalone PNGs. Layout and contrast in the NITELAH app require an in-app check.

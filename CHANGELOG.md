# Changelog

## v1.5.0 · 2026-12-16
- Usage classification: software UI icons (SVG) vs app icons (flat-3D),
  docs/icon-usage.md + per-icon usage.json (31 app candidates)
- All seven JSON sample sheets regenerated from renderer prompts
- SVG audit B-item geometry fixes (threshold, axes, dna, bandage,
  hospital, dumbbell, type, component)

## v1.4.0 · 2026-12-16
- Style presets as machine-readable JSON (`examples/icon-sets/presets/`)
- Geometry JSON Schema (`skills/instructions/references/geometry.schema.json`)
- Renderer regression tests (`tools/test_renderers.py`)
- Cutout tool in repo (`tools/cutout_icons.py`)

## v1.3.0 · 2026-12-16
- Geometry JSON for all 84 icons + `render_svg_from_json.py`
  (168 SVG byte-identical to shipped set)

## v1.2.0 · 2026-12-16
- `render_from_json.py`: style JSON compiles to generation prompt
- Icon flaw-fix pass, QA log entries

## v1.1.1 · 2026-12-16
- All five style presets sample-verified; spec-compliance rules

## v1.1.0 · 2026-12-16
- Five JSON style presets

## v1.0.0 · 2026-12-16
- Seven icon sets (84 icons), SVG outline+duotone, JSON configs,
  design spec, QA gates

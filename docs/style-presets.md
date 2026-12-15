# JSON Style Presets

One silhouette set, many materials. A preset is a drop-in `shared` block for
the JSON track: keep each icon's `inspiration` and `colors`, swap `shared`,
and the whole set re-renders in the new material. All presets keep the same
composition rules — front-facing orthographic, centered, scale 0.75, generous
padding — so sets stay comparable across styles.

| Preset | Material | Background | Best for |
| --- | --- | --- | --- |
| `flat-3d-resin` (flagship) | matte molded resin, shallow bevel | transparent / off-white | app icons, product art, marketing |
| `frosted-glass` | translucent milky glass, inner glow | soft two-tone gradient | spatial / OS-adjacent surfaces, Vision-style UI |
| `dark-neon` | glowing neon tube, dark glassy core | near-black navy | AI/dev tools, dark-mode heroes, launch visuals |
| `clay-pastel` | soft air-dry clay, fingerprint matte | warm cream | consumer, health, education, friendly brands |
| `blueprint-iso` | white line on blueprint blue, isometric | blueprint blue grid | architecture, engineering, technical docs |

## shared blocks

### flat-3d-resin (flagship, verified on all seven sets)
```json
{ "style": "flat 3D", "perspective": "front-facing, orthographic", "centered": true,
  "scale": 0.75,
  "background": { "color": "transparent", "type": "transparent", "gradient": false, "padding": "medium" },
  "dimensions": { "canvas_width": 1024, "canvas_height": 1024, "icon_width_ratio": 0.75, "icon_height_ratio": 0.75 },
  "lighting": { "type": "soft directional", "direction": "top-right",
                "shadow": { "enabled": true, "type": "soft", "opacity": 0.2, "angle": 45 } },
  "materials": { "body": "matte molded resin", "accent": "satin molded resin",
                 "secondary": "satin molded resin bevel" } }
```

### frosted-glass (verified: spatial set)
```json
{ "style": "frosted glass", "perspective": "front-facing, orthographic", "centered": true,
  "scale": 0.75,
  "background": { "color": "#F6E8DD", "type": "gradient", "gradient": true, "padding": "medium" },
  "dimensions": { "canvas_width": 1024, "canvas_height": 1024, "icon_width_ratio": 0.75, "icon_height_ratio": 0.75 },
  "lighting": { "type": "soft directional", "direction": "top-right",
                "shadow": { "enabled": true, "type": "soft", "opacity": 0.15, "angle": 45 } },
  "materials": { "body": "translucent frosted glass", "accent": "warm inner glow",
                 "secondary": "polished glass bevel" } }
```

### dark-neon (verified: ai-agent set)
```json
{ "style": "dark neon line", "perspective": "front-facing, orthographic", "centered": true,
  "scale": 0.75,
  "background": { "color": "#0B0B18", "type": "solid", "gradient": false, "padding": "medium" },
  "dimensions": { "canvas_width": 1024, "canvas_height": 1024, "icon_width_ratio": 0.75, "icon_height_ratio": 0.75 },
  "lighting": { "type": "emissive glow", "direction": "top-right",
                "shadow": { "enabled": true, "type": "soft", "opacity": 0.3, "angle": 90 } },
  "materials": { "body": "glowing neon tube", "accent": "cyan neon accent",
                 "secondary": "dark glassy core" } }
```

### clay-pastel (verified: commerce set)
```json
{ "style": "soft clay", "perspective": "front-facing, orthographic", "centered": true,
  "scale": 0.75,
  "background": { "color": "#FBF3E7", "type": "solid", "gradient": false, "padding": "medium" },
  "dimensions": { "canvas_width": 1024, "canvas_height": 1024, "icon_width_ratio": 0.75, "icon_height_ratio": 0.75 },
  "lighting": { "type": "soft directional", "direction": "top-right",
                "shadow": { "enabled": true, "type": "soft", "opacity": 0.15, "angle": 45 } },
  "materials": { "body": "matte air-dry clay", "accent": "pastel clay accent",
                 "secondary": "hand-rolled clay edge" } }
```

### blueprint-iso (verified: spatial set)
```json
{ "style": "blueprint isometric", "perspective": "isometric", "centered": true,
  "scale": 0.75,
  "background": { "color": "#14467C", "type": "solid", "gradient": false, "padding": "medium" },
  "dimensions": { "canvas_width": 1024, "canvas_height": 1024, "icon_width_ratio": 0.75, "icon_height_ratio": 0.75 },
  "lighting": { "type": "flat", "direction": "top-right",
                "shadow": { "enabled": false, "type": "soft", "opacity": 0.0, "angle": 45 } },
  "materials": { "body": "white blueprint line", "accent": "pale cyan dimension line",
                 "secondary": "hatched blueprint fill" } }
```

## Spec compliance (every preset, no exceptions)

Presets change material only. They inherit the full icon design spec
(`docs/icon-design-spec.md`):
- Same silhouettes and semantics as the SVG set — a compass stays a compass
  dial, never a drawing compass; semantic drift fails QA.
- 24-grid proportions: icon occupies ~75% of canvas (scale 0.75), centered,
  optical size matched across the set, nothing clipped at the frame.
- One light direction (top-right), one material, one palette family per set.
- No text, labels, numbers or watermarks inside icons.
- Sample sheet QA before a preset ships: 12/12 present, semantics match the
  SVG names, consistent size/material/light, generous padding.
- Cutouts: sample sheets are sliced into per-icon transparent PNGs for
  direct use; the JSON remains the source of truth for regeneration.

## Rules
- Never mix presets inside one set. One set, one material, one light.
- Colors stay in the set's hue family; presets change material, not identity.
- A new preset ships only after a full 12-icon sample sheet passes the same
  visual QA as the flagship (count, semantics, consistency, no stray text).

# Icon Usage Classification — 软件图标 vs App 图标

Two different jobs, two different deliverables. Do not mix them.

## 软件界面图标 (software UI icons) — SVG outline / duotone

- **Where**: inside an app or website — toolbars, tab bars, sidebars,
  menus, buttons, list rows.
- **Sizes**: 16 / 20 / 24 / 32 / 48 px. Must stay legible at 16 px.
- **Form**: 24 grid, 1.75 stroke, `currentColor`, transparent background.
  Outline for dense UI, duotone for emphasis / selected states.
- **Rules**: one metaphor, no material, no shadow, no color baked in
  (color comes from CSS `color`). Never use flat-3D renders here —
  they turn to mush below 48 px.

## App 图标 (app icons) — JSON flat-3D / presets

- **Where**: home-screen launcher, app store listing, splash / hero,
  marketing, social avatar.
- **Sizes**: 180 / 192 / 512 / 1024 px. Read at a glance from arm's length.
- **Form**: one bold silhouette, material + light (flat-3D resin flagship;
  frosted-glass / dark-neon / clay-pastel / blueprint-iso presets),
  generated from the style JSON, delivered as transparent PNG cutouts.
- **Rules**: single object, no text, no UI chrome, generous padding
  (scale 0.75). Never use the 1.75-stroke SVG as a launcher icon —
  it reads as a wireframe at 180 px.

## Per-set adaptation

| Set | UI icons (SVG) | App icons (flat-3D) | Notes |
| --- | --- | --- | --- |
| spatial | primary | secondary | floor-plan / compass / cube carry a launcher; point-cloud / axes-3d are UI-only |
| ai-agent | primary | primary | bot / sparkles / wand are strong launcher marks |
| commerce | primary | secondary | storefront / coffee / bag work as shop app icons |
| core-ui | primary | — | generic UI vocabulary; not brand marks |
| medical | primary | primary | cross / stethoscope / tooth are clinic-app ready |
| fitness | primary | primary | dumbbell / flame / kettlebell are gym-app ready |
| design | primary | secondary | pen-tool / palette / cursor for creative tools |

Per-icon flags live in `examples/icon-sets/usage.json`:
`ui` (software interface), `app` (launcher/marketing candidate),
`both`. A `both` icon ships in both tracks from the same JSON source.

---
name: altn-svg-design
description: Design editable SVG interface icons and icon families. Use for SVG source files, vector icon geometry, optical variants at specific pixel sizes, or light and dark icon previews.
---

# ALTN SVG Design

0. **Scan before drawing.** In an existing project, profile the house style first:
   `python3 tools/icon_audit.py <project> --profile` — it detects installed icon
   libraries (Lucide, Heroicons, Radix, Material, Phosphor, Tabler, Iconify) from
   package.json and infers the dominant grid, stroke width, cap and join from
   neighbouring SVGs. Reuse an existing icon when the meaning matches; only draw
   what is missing, matching the profile exactly.
1. Confirm the icon's meaning, neighbors in the same set, intended sizes, and foreground treatment. Use a 24 px master when size is unspecified. Create a separate 16 px variant when required.
2. Follow `docs/icon-design-spec.md` in this repo: 24 grid, 20 live area, 1.75 px stroke (2.25-equivalent at 16 px), round cap/join, radius 2/1, >=2 px gaps, keyline optical sizing (square 18, circle 20, vertical 16x20, horizontal 20x16), optical centering over geometric. Ship outline + duotone (accent fill `currentColor` at 14%) variants unless the brief says otherwise. The seven reference sets in `examples/icon-sets/` (spatial, ai-agent, commerce, core-ui, medical, fitness, design) are the quality bar: match or beat them. Match visual weight across silhouettes and compensate for open space in crescents, arrows, and similarly asymmetric shapes.
3. Author editable SVG with simple paths and primitive shapes. Use `currentColor` for single-color assets when appropriate. Preserve transparency and avoid embedded raster images. Refer to the editable [24 px](assets/nitelah/24px) and [16 px](assets/nitelah/16px) NITELAH assets for a worked example.
4. Tune the 16 px design at its actual size. Remove secondary details, preserve characteristic openings, and adjust the stroke and spacing as needed. The NITELAH 16 px sun drops diagonal rays. The 16 px eye mask drops the eyelid lines and retains its nose notch.
5. Filled/active states: derive from the outline master — same silhouette, filled
   with `currentColor`, counters kept as transparent cutouts (never painted white,
   which becomes a white block in dark mode). Balance the optical centre, not just
   the geometric centre, for arrows, crescents and play triangles.
6. **Self-QA, multi-dimensional, before delivery:** render every icon at 16/24/48 px, on light and dark, and inside a realistic UI surface (sidebar, cards, toolbar, tab bar); run `python3 tools/qa_icon_sets.py` (schema, rendered padding, ink-coverage outliers, duplicate silhouettes). A gear must have teeth, a pin must taper, a database uses elliptical arcs — log every rejected draft in `docs/qa-log.md` with what it read as and the fix. **Audit before delivery:** `python3 tools/icon_audit.py <dir> --gallery gallery.html`
   checks viewBox, per-grid stroke consistency, hard-coded white/black, duplicate
   ids and embedded rasters, and renders a light/dark gallery with a squint-blur
   toggle. Fix every error; report warnings you keep.
7. Deliver one SVG per icon and size with predictable filenames. Parse the SVGs and, when a renderer is available, inspect each at its target size on light and dark backgrounds. Report which checks ran. Include a preview and size or stroke notes when requested.

For a combined design and rendering request, deliver the vector assets and a plain-text brief describing silhouettes, colors, framing, and material. The JSON Icon Maker workflow converts the brief to generation settings.

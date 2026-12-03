---
name: altn-svg-design
description: Design editable SVG interface icons and icon families. Use for SVG source files, vector icon geometry, optical variants at specific pixel sizes, or light and dark icon previews.
---

# ALTN SVG Design

1. Confirm the icon's meaning, neighbors in the same set, intended sizes, and foreground treatment. Use a 24 px master when size is unspecified. Create a separate 16 px variant when required.
2. Set the viewBox, stroke width, cap and join styles, and visual margins for the set. Start with a 2 px stroke on the 24 px grid if the brief leaves stroke unspecified. Match visual weight across silhouettes and compensate for open space in crescents, arrows, and similarly asymmetric shapes.
3. Author editable SVG with simple paths and primitive shapes. Use `currentColor` for single-color assets when appropriate. Preserve transparency and avoid embedded raster images. Refer to the editable [24 px](assets/nitelah/24px) and [16 px](assets/nitelah/16px) NITELAH assets for a worked example.
4. Tune the 16 px design at its actual size. Remove secondary details, preserve characteristic openings, and adjust the stroke and spacing as needed. The NITELAH 16 px sun drops diagonal rays. The 16 px eye mask drops the eyelid lines and retains its nose notch.
5. Deliver one SVG per icon and size with predictable filenames. Parse the SVGs and, when a renderer is available, inspect each at its target size on light and dark backgrounds. Report which checks ran. Include a preview and size or stroke notes when requested.

For a combined design and rendering request, deliver the vector assets and a plain-text brief describing silhouettes, colors, framing, and material. The JSON Icon Maker workflow converts the brief to generation settings.

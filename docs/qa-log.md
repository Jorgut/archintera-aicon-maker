# QA Log — rejected drafts and fixes

Rule: every rejected icon records what it read as, why, and the fix.
A repeated defect class means the spec is missing a rule — patch the spec first.

| Icon | Read as | Cause | Fix |
| --- | --- | --- | --- |
| settings gear | sun | ring + spokes, no teeth | toothed outline polygon + center hole |
| site-pin | letter P | arc swept the short way under the circle | sweep 280° over the top to the taper point |
| database | bucket | circular arcs for layer lines | elliptical arcs matching the top ellipse |
| floor-plan | hook in a box | door-swing arc outside the room | hinge inside, leaf line + quarter arc |
| window/card/calendar | frame with nubs | round caps protruding past T-junctions | divider lines stop inside the frame |
| headset | eyes | flat rounded rect + two lens circles | replaced by panorama-360 sphere wireframe |
| axes-3d | person | dot endpoints on a Y shape | arrowheads on all three axes |
| pill | chain link | diagonal capsule arcs misjoined | horizontal capsule, divider, half tint |
| syringe | hammer | barrel/plunger proportions off-axis | parametric diagonal barrel, flange, needle |
| dna | A-frame | straight crossing strands | sampled sine strands + rungs at crossings |
| flame | teardrop | bezier point count not 3k+1, path left open | closed 16-point bezier, inner flame 13-point |
| steps | broken curves | bezier chain truncated | rotated ellipse footprints + toe dots |
| activity-rings | target duplicate | concentric circles like target | replaced by heart-rate (heart + ECG line) |
| stairs | scribble | handrail line crossing the section | removed; closed section silhouette only |
| workflow | tangled arrow | curved connector into node side | elbow connector into node top with arrowhead |
| hospital | shopping bag | roof lines read as a handle | flat roof, door, cross |
| v1 preview (all) | crude/jaggy | PIL raster preview + 2px stroke | real SVG renderer (cairosvg), 1.75 stroke, duotone layer |

Verification dimensions per release: large sheet per set, 16/24/48 px true-size
renders, dark mode sheet, realistic UI context (sidebar/cards/toolbar/tab bar),
automated gates (XML/viewBox, rendered padding, ink outliers, duplicate
silhouettes, JSON schema). Video and marketing assets may only use icons that
passed all gates.
| route (3D sample) | question mark | S-curve + pin read as ? | explicit S-ribbon path, start circle + pin |
| floor-plan (3D) | cross in plan | generator added medical cross | prompt forbids cross symbol |
| bot (cutout) | broken antenna | cell crop clipped antenna | regenerated sheet, antennae intact |
| code (3D) | curly braces {} | semantic drift from </> | prompt spells angle brackets + slash |
| workflow (3D) | share nodes | nodes too abstract | two rectangles + elbow arrow |
| shapes (cutout) | circle clipped | group wider than cell | smaller group with margin |
| compass (blueprint) | drawing compass | semantic drift | navigation dial specified, regenerated |
| syringe (3D) | tiny vs set | scale inconsistency | renderer prompt from JSON fixes scale 0.75 |
| JSON->image chain | hand-translated prompt | no program read the JSON | tools/render_from_json.py compiles config to prompt deterministically |

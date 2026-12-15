#!/usr/bin/env python3
"""Render SVG icons deterministically from AICON geometry JSON.

Companion to render_from_json.py: that one compiles the style JSON into
an image-generation prompt (flat 3D / presets); this one compiles the
geometry JSON into editable SVG (outline + duotone). Together they make
JSON the single source of truth for every format:

  geometry JSON --render_svg_from_json.py--> SVG outline / duotone
  style JSON    --render_from_json.py-----> flat-3D / preset render prompt
  sample sheet  --cutout------------------> transparent PNG per icon

Usage:
  python3 tools/render_svg_from_json.py examples/icon-sets/geometry/medical.json out/
"""
import json, math, os, sys

def prim_path(p):
    k = p['kind']
    if k == 'line':
        return f"M{p['x1']} {p['y1']}L{p['x2']} {p['y2']}"
    if k == 'poly':
        pts = p['points']
        d = f"M{pts[0][0]} {pts[0][1]}" + ''.join(f"L{x} {y}" for x, y in pts[1:])
        return d + ('Z' if p['closed'] else '')
    if k == 'rect':
        x, y, w, h, r = p['x'], p['y'], p['w'], p['h'], p['r']
        return (f"M{x+r} {y}H{x+w-r}A{r} {r} 0 0 1 {x+w} {y+r}V{y+h-r}"
                f"A{r} {r} 0 0 1 {x+w-r} {y+h}H{x+r}A{r} {r} 0 0 1 {x} {y+h-r}"
                f"V{y+r}A{r} {r} 0 0 1 {x+r} {y}Z")
    if k == 'circle':
        cx, cy, r = p['cx'], p['cy'], p['r']
        return f"M{cx-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0"
    if k in ('arc', 'earc'):
        cx, cy = p['cx'], p['cy']
        rx = p.get('rx', p.get('r')); ry = p.get('ry', p.get('r'))
        a0, a1 = p['a0'], p['a1']
        x0 = cx + rx * math.cos(math.radians(a0)); y0 = cy + ry * math.sin(math.radians(a0))
        x1 = cx + rx * math.cos(math.radians(a1)); y1 = cy + ry * math.sin(math.radians(a1))
        large = 1 if abs(a1 - a0) > 180 else 0
        sweep = 1 if a1 > a0 else 0
        return f"M{x0:.2f} {y0:.2f}A{rx} {ry} 0 {large} {sweep} {x1:.2f} {y1:.2f}"
    if k == 'ellipse':
        cx, cy, rx, ry, rot = p['cx'], p['cy'], p['rx'], p['ry'], p['rot']
        return f"M{cx-rx} {cy}a{rx} {ry} {rot} 1 0 {2*rx} 0a{rx} {ry} {rot} 1 0 {-2*rx} 0"
    if k == 'bez':
        pts = p['points']
        d = f"M{pts[0][0]} {pts[0][1]}"
        for i in range(1, len(pts) - 2, 3):
            d += f"C{pts[i][0]} {pts[i][1]} {pts[i+1][0]} {pts[i+1][1]} {pts[i+2][0]} {pts[i+2][1]}"
        return d
    raise ValueError(k)

def svg_doc(icon, system, duotone):
    parts = []
    if duotone:
        for p in icon['accent_geometry']:
            if p['kind'] == 'dot':
                parts.append(f'<circle cx="{p["cx"]}" cy="{p["cy"]}" r="{p["r"]}" '
                             f'fill="currentColor" fill-opacity="{system["duotone_fill_opacity"]}"/>')
            else:
                parts.append(f'<path d="{prim_path(p)}" fill="currentColor" '
                             f'fill-opacity="{system["duotone_fill_opacity"]}" stroke="none"/>')
    for p in icon['geometry']:
        if p['kind'] == 'dot':
            parts.append(f'<circle cx="{p["cx"]}" cy="{p["cy"]}" r="{p["r"]}" fill="currentColor"/>')
        else:
            parts.append(f'<path d="{prim_path(p)}" fill="none" stroke="currentColor" '
                         f'stroke-width="{system["stroke"]}" stroke-linecap="{system["cap"]}" '
                         f'stroke-linejoin="{system["join"]}"/>')
    g = system['grid']
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{g}" height="{g}" '
            f'viewBox="0 0 {g} {g}">{"".join(parts)}</svg>\n')

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    doc = json.load(open(sys.argv[1]))['icon_set']
    out = sys.argv[2]
    for variant, duotone in (('svg-outline', False), ('svg-duotone', True)):
        os.makedirs(os.path.join(out, variant), exist_ok=True)
        for icon in doc['icons']:
            path = os.path.join(out, variant, icon['type'] + '.svg')
            open(path, 'w').write(svg_doc(icon, doc['system'], duotone))
    print(f"{doc['name']}: {len(doc['icons'])} icons x2 variants -> {out}")

if __name__ == '__main__':
    main()

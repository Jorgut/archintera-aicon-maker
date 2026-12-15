#!/usr/bin/env python3
"""Render prompts deterministically from an AICON JSON config.

The JSON is the source of truth: this script reads a schema-validated
`icon` / `icon_set` config and compiles every field into the exact
image-generation prompt — style, perspective, scale, background,
materials, lighting, per-icon inspiration and colors. No hand-written
prompt in between: change the JSON, the prompt changes.

Usage:
  python3 tools/render_from_json.py examples/icon-sets/json/medical.json
  python3 tools/render_from_json.py config.json --icon stethoscope
  python3 tools/render_from_json.py config.json --sheet   # one contact sheet

Output is the prompt text (stdout), ready for any image generator.
"""
import argparse, json, os, sys

SCHEMA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..',
                      'skills/instructions/references/icon-config.schema.json')

def load(path):
    cfg = json.load(open(path))
    try:
        import jsonschema
        jsonschema.validate(cfg, json.load(open(SCHEMA)))
    except ImportError:
        print('warning: jsonschema not installed, skipping validation',
              file=sys.stderr)
    if 'icon_set' in cfg:
        return cfg['icon_set']['name'], cfg['icon_set']['shared'], cfg['icon_set']['icons']
    icon = cfg['icon']
    shared = {k: icon[k] for k in
              ('style', 'perspective', 'centered', 'scale', 'background',
               'dimensions', 'lighting', 'materials')}
    return icon.get('type', 'icon'), shared, [icon]

def shared_phrase(sh):
    bg = sh['background']
    bg_txt = ('transparent background' if bg['type'] == 'transparent'
              else f"{bg['type']} background {bg['color']}")
    shadow = sh['lighting']['shadow']
    shadow_txt = (f"{shadow['type']} shadow at {int(shadow['opacity']*100)}% opacity"
                  if shadow['enabled'] else 'no shadow')
    return (f"{sh['style']} style, {sh['perspective']} view, "
            f"{'centered' if sh['centered'] else 'off-center'}, "
            f"icon occupying {int(sh['scale']*100)}% of a "
            f"{sh['dimensions']['canvas_width']}x{sh['dimensions']['canvas_height']} canvas, "
            f"{bg_txt}, {bg['padding']} padding, "
            f"body material {sh['materials']['body']}, "
            f"accent material {sh['materials']['accent']}, "
            f"secondary {sh['materials']['secondary']}, "
            f"{sh['lighting']['type']} lighting from the {sh['lighting']['direction']}, "
            f"{shadow_txt}")

def icon_phrase(icon):
    c = icon['colors']
    return (f"{icon['type']}: {icon['inspiration']} "
            f"Colors body {c['body_main']}, accent {c['accent']}, "
            f"secondary {c['details']['secondary']}, "
            f"shadow base {c['details']['shadow_base']}. "
            f"Texture: {icon['details']['texture']}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('config')
    ap.add_argument('--icon', help='render one icon by type')
    ap.add_argument('--sheet', action='store_true',
                    help='one contact-sheet prompt for the whole set')
    args = ap.parse_args()
    name, shared, icons = load(args.config)
    if args.icon:
        icons = [i for i in icons if i['type'] == args.icon]
        if not icons:
            sys.exit(f'no icon named {args.icon}')
    if args.sheet:
        listing = ' '.join(f"{n+1}. {icon_phrase(i)}" for n, i in enumerate(icons))
        print(f"Contact sheet of {len(icons)} icons from set \"{name}\", "
              f"4 columns by {len(icons)//4} rows, no text, no labels, "
              f"icons floating directly on the background with no tiles. "
              f"Shared style for every icon: {shared_phrase(shared)}. "
              f"Icons in order: {listing} "
              f"Same visual size, material and lighting across all icons, "
              f"each fully inside its cell with clear margin.")
    else:
        for icon in icons:
            print(f"[{icon['type']}] {icon_phrase(icon)} "
                  f"Shared style: {shared_phrase(shared)}.")

if __name__ == '__main__':
    main()

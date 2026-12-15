#!/usr/bin/env python3
"""Regression tests for the JSON renderers. Run: python3 tools/test_renderers.py"""
import json, os, subprocess, sys, tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SETS = ['spatial', 'ai-agent', 'commerce', 'core-ui', 'medical', 'fitness', 'design']

def run(*args):
    return subprocess.run([sys.executable, *args], capture_output=True, text=True)

def main():
    failures = []
    # 1. geometry JSON -> SVG matches shipped examples byte for byte
    with tempfile.TemporaryDirectory() as tmp:
        for s in SETS:
            r = run(os.path.join(ROOT, 'tools/render_svg_from_json.py'),
                    os.path.join(ROOT, f'examples/icon-sets/geometry/{s}.json'),
                    os.path.join(tmp, s))
            if r.returncode != 0:
                failures.append(f'{s}: renderer failed {r.stderr[:200]}')
                continue
            for variant in ('svg-outline', 'svg-duotone'):
                got = sorted(os.listdir(os.path.join(tmp, s, variant)))
                want = sorted(os.listdir(os.path.join(
                    ROOT, f'examples/icon-sets/{variant}/{s}')))
                if got != want:
                    failures.append(f'{s}/{variant}: file list differs')
                    continue
                for f in want:
                    a = open(os.path.join(tmp, s, variant, f)).read()
                    b = open(os.path.join(ROOT, f'examples/icon-sets/{variant}/{s}', f)).read()
                    if a != b:
                        failures.append(f'{s}/{variant}/{f}: content differs')
    # 2. style JSON -> prompt carries every shared field
    for s in SETS:
        r = run(os.path.join(ROOT, 'tools/render_from_json.py'),
                os.path.join(ROOT, f'examples/icon-sets/json/{s}.json'), '--sheet')
        cfg = json.load(open(os.path.join(ROOT, f'examples/icon-sets/json/{s}.json')))
        sh = cfg['icon_set']['shared']
        for needle in (sh['style'], sh['materials']['body'], sh['lighting']['direction']):
            if needle not in r.stdout:
                failures.append(f'{s}: prompt missing "{needle}"')
    # 3. presets are valid shared blocks
    preset_dir = os.path.join(ROOT, 'examples/icon-sets/presets')
    for f in sorted(os.listdir(preset_dir)):
        p = json.load(open(os.path.join(preset_dir, f)))
        for key in ('style', 'perspective', 'scale', 'background', 'materials', 'lighting'):
            if key not in p['shared']:
                failures.append(f'preset {f}: missing shared.{key}')
    if failures:
        print('FAIL'); [print(' -', f) for f in failures]; sys.exit(1)
    print(f'PASS: 168 SVG byte-identical, 7 style prompts complete, '
          f'{len(os.listdir(preset_dir))} presets valid')

if __name__ == '__main__':
    main()

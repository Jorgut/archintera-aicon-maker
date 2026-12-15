#!/usr/bin/env python3
"""Zero-dependency SVG icon audit + existing-library profiler.

Usage:
  python3 tools/icon_audit.py <path> [--json report.json] [--gallery gallery.html]
  python3 tools/icon_audit.py <project> --profile   # infer the house icon style first

Checks per icon: viewBox present, stroke-width consistency across the set,
hard-coded white/black (dark-mode white-block risk), duplicate ids,
embedded raster images, currentColor usage, missing <title> for standalone files.
Exit code 1 when any error-severity finding exists, so it can gate CI.
"""
import argparse, collections, html, json, os, re, sys
import xml.etree.ElementTree as ET

INLINE_EXT = {".html", ".htm", ".tsx", ".jsx", ".vue", ".svelte", ".astro"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "vendor"}
LIBRARIES = {
    "lucide": ["lucide-react", "lucide-vue-next", "lucide"],
    "heroicons": ["@heroicons/react", "@heroicons/vue"],
    "radix": ["@radix-ui/react-icons"],
    "material": ["@mui/icons-material", "material-symbols", "@material-symbols"],
    "phosphor": ["@phosphor-icons/react", "phosphor-react"],
    "tabler": ["@tabler/icons-react", "@tabler/icons"],
    "react-icons": ["react-icons"],
    "iconify": ["@iconify/react", "@iconify/vue", "iconify"],
}
WHITE = {"#fff", "#ffffff", "white", "rgb(255,255,255)"}
BLACK = {"#000", "#000000", "black", "rgb(0,0,0)"}

def iter_files(root):
    if os.path.isfile(root):
        yield root; return
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for fn in sorted(fns):
            if os.path.splitext(fn)[1].lower() in INLINE_EXT | {".svg"}:
                yield os.path.join(dp, fn)

def svgs_in(path):
    text = open(path, encoding="utf-8", errors="ignore").read()
    if path.lower().endswith(".svg"):
        return [text]
    return re.findall(r"<svg\b.*?</svg>", text, re.S | re.I)

def local(tag): return tag.rsplit("}", 1)[-1]

def audit_one(svg, source):
    f = []
    try:
        root = ET.fromstring(svg)
    except ET.ParseError as e:
        return [{"severity": "error", "check": "parse", "source": source, "detail": str(e)}], {}
    if not root.get("viewBox"):
        f.append({"severity": "error", "check": "viewBox", "source": source,
                  "detail": "missing viewBox; icon will not scale predictably"})
    ids, strokes, colors = [], [], set()
    has_title = any(local(e.tag) == "title" for e in root.iter())
    for e in root.iter():
        if e.get("id"): ids.append(e.get("id"))
        for attr in ("stroke-width", "strokeWidth"):
            if e.get(attr): strokes.append(e.get(attr))
        for attr in ("fill", "stroke"):
            v = (e.get(attr) or "").strip().lower().replace(" ", "")
            if v and v not in ("none", "currentcolor", "transparent"): colors.add(v)
        if local(e.tag) == "image":
            f.append({"severity": "warning", "check": "raster", "source": source,
                      "detail": "embedded raster <image>; prefer editable paths"})
    for dup, n in collections.Counter(ids).items():
        if n > 1:
            f.append({"severity": "error", "check": "duplicate-id", "source": source,
                      "detail": f"id '{dup}' used {n} times; gradients/masks will collide"})
    for c in sorted(colors & WHITE):
        f.append({"severity": "warning", "check": "hardcoded-white", "source": source,
                  "detail": f"{c} paints a white block on dark backgrounds; use currentColor or transparent cutouts"})
    for c in sorted(colors & BLACK):
        f.append({"severity": "warning", "check": "hardcoded-black", "source": source,
                  "detail": f"{c} disappears on dark backgrounds; use currentColor"})
    if source.lower().endswith(".svg") and not has_title:
        f.append({"severity": "info", "check": "title", "source": source,
                  "detail": "no <title>; add one when the icon carries meaning alone"})
    meta = {"viewBox": root.get("viewBox"), "stroke_widths": sorted(set(strokes)),
            "colors": sorted(colors), "uses_current_color": "currentcolor" in svg.lower(),
            "cap": root.get("stroke-linecap"), "join": root.get("stroke-linejoin")}
    return f, meta

def profile(root):
    """Infer house style: installed icon libraries + geometry of neighbouring SVGs."""
    libs = []
    pkg = os.path.join(root, "package.json") if os.path.isdir(root) else None
    if pkg and os.path.exists(pkg):
        try:
            deps = {}
            data = json.load(open(pkg, encoding="utf-8"))
            for k in ("dependencies", "devDependencies"): deps.update(data.get(k, {}))
            for name, pkgs in LIBRARIES.items():
                hit = [p for p in pkgs if p in deps]
                if hit: libs.append({"library": name, "packages": hit})
        except (ValueError, OSError):
            pass
    grids, strokes, caps, joins = collections.Counter(), collections.Counter(), collections.Counter(), collections.Counter()
    names = []
    for path in iter_files(root):
        for svg in svgs_in(path):
            _, meta = audit_one(svg, path)
            if meta.get("viewBox"): grids[meta["viewBox"]] += 1
            for s in meta.get("stroke_widths", []): strokes[s] += 1
            if meta.get("cap"): caps[meta["cap"]] += 1
            if meta.get("join"): joins[meta["join"]] += 1
        if path.lower().endswith(".svg"):
            names.append(os.path.splitext(os.path.basename(path))[0])
    top = lambda c: c.most_common(1)[0][0] if c else None
    return {"libraries": libs, "existing_icons": sorted(names),
            "dominant_viewBox": top(grids), "dominant_stroke_width": top(strokes),
            "stroke_linecap": top(caps), "stroke_linejoin": top(joins),
            "advice": ("Reuse an existing icon when the meaning matches; when drawing new, "
                       "match dominant_viewBox/stroke/cap/join exactly and use currentColor.")}

def gallery(items, out):
    cells = []
    for source, svg in items:
        safe = re.sub(r"<script.*?</script>", "", svg, flags=re.S | re.I)
        cells.append(f"<figure><div class='row'><span class='light'>{safe}</span>"
                     f"<span class='dark'>{safe}</span></div>"
                     f"<figcaption>{html.escape(os.path.basename(source))}</figcaption></figure>")
    doc = ("<!doctype html><meta charset=utf-8><title>Icon audit gallery</title>"
           "<style>body{font-family:system-ui;margin:24px}figure{display:inline-block;margin:8px;text-align:center}"
           ".row{display:flex}.light,.dark{padding:16px;display:grid;place-items:center}"
           ".light{background:#fff;color:#111}.dark{background:#111;color:#fff}"
           "svg{width:48px;height:48px}body.squint svg{filter:blur(2px)}</style>"
           "<h1>Icon gallery — light / dark</h1>"
           "<label><input type=checkbox onchange=\"document.body.classList.toggle('squint',this.checked)\">"
           " squint test (blur)</label><div>" + "".join(cells) + "</div>")
    open(out, "w", encoding="utf-8").write(doc)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path"); ap.add_argument("--json"); ap.add_argument("--gallery")
    ap.add_argument("--profile", action="store_true", help="print house-style profile and exit")
    a = ap.parse_args()
    if a.profile:
        print(json.dumps(profile(a.path), indent=2, ensure_ascii=False)); return 0
    findings, items = [], []
    strokes_by_grid = collections.defaultdict(collections.Counter)
    for path in iter_files(a.path):
        for svg in svgs_in(path):
            items.append((path, svg))
            f, meta = audit_one(svg, path); findings += f
            for s in meta.get("stroke_widths", []):
                strokes_by_grid[meta.get("viewBox")][s] += 1
    for grid, widths in strokes_by_grid.items():
        if len(widths) > 1:  # per-grid: 16px and 24px variants may legitimately differ
            findings.append({"severity": "warning", "check": "stroke-consistency", "source": a.path,
                             "detail": f"grid {grid} mixes stroke widths {dict(widths)}; one grid, one stroke"})
    report = {"icons": len(items), "findings": findings,
              "errors": sum(1 for f in findings if f["severity"] == "error")}
    if a.json: open(a.json, "w", encoding="utf-8").write(json.dumps(report, indent=2, ensure_ascii=False))
    if a.gallery: gallery(items, a.gallery)
    for f in findings: print(f"{f['severity']:7} {f['check']:18} {f['source']} — {f['detail']}")
    print(f"{len(items)} icon(s), {report['errors']} error(s), {len(findings)} finding(s)")
    return 1 if report["errors"] else 0

if __name__ == "__main__":
    sys.exit(main())

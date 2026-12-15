# Aicon Maker by ArchIntera

**Version v1.5.0 · 2026-12-16**

**One icon brief, two deliverables:** editable SVG interface icons — matched to the
icon library already in your project and audited before delivery — and a reusable
JSON render config for the same set as 3D / skeuomorphic artwork. Most icon skills
stop at the vector; this one carries the same silhouettes into rendered product art.

## Install (one line)

```sh
npx skills add Jorgut/archintera-aicon-maker
# or, from a clone, into the current project:
sh install.sh all        # codex (.agents) + claude (.claude) + cursor (.cursor)
```

## How it works

1. **Scan first.** `python3 tools/icon_audit.py <project> --profile` detects installed
   libraries (Lucide, Heroicons, Radix, Material, Phosphor, Tabler, Iconify) and
   infers your dominant grid, stroke, cap and join from neighbouring SVGs.
   Existing icons are reused; only the missing ones are drawn, to match.
2. **Draw per size.** 24 px master (1.75 px stroke, duotone accent layer) and a separately simplified 16 px
   variant (1.5 px) — details are removed, not just scaled. `currentColor`,
   transparent cutouts, filled/active states derived from the outline master.
3. **Audit before delivery.** `python3 tools/icon_audit.py <dir> --gallery gallery.html`
   — zero-dependency Python: viewBox, per-grid stroke consistency, hard-coded
   white/black (dark-mode white blocks), duplicate ids, embedded rasters, plus a
   light/dark gallery with a squint-blur toggle. Exit code gates CI.
4. **Same set, rendered.** The JSON Icon Maker turns the confirmed silhouettes into a
   schema-validated `icon` / `icon_set` config — shared canvas, material, light —
   for 3D product artwork. This is the part vector-only skills do not have.


## Icon sets v2 — seven domains, dual track

84 production icons in seven sets — spatial, ai-agent, commerce, core-ui,
medical, fitness, design — each shipped twice from one silhouette source:

- **SVG track** ([`examples/icon-sets/svg-outline`](examples/icon-sets/svg-outline) +
  [`svg-duotone`](examples/icon-sets/svg-duotone)): 24 grid, 1.75 stroke, round
  cap/join, 20 live area, `currentColor`. Outline for toolbars, duotone
  (accent fill at 14%) for cards and empty states.
- **JSON track** ([`examples/icon-sets/json`](examples/icon-sets/json)): the same
  sets as schema-validated `icon_set` configs — flat 3D, matte molded resin,
  top-right soft light — for app icons and marketing art.

The system is specified in [`docs/icon-design-spec.md`](docs/icon-design-spec.md)
(grid, keylines, optical centering, QA gates, iteration loop) and every rejected
draft is logged in [`docs/qa-log.md`](docs/qa-log.md). Regenerate and verify:

```sh
python3 tools/build_icon_sets.py   # rebuild SVG + JSON + sheets from primitives
python3 tools/qa_icon_sets.py      # schema + render + ink + duplicate gates
python3 tools/render_from_json.py examples/icon-sets/json/medical.json --sheet
# ^ compiles the JSON config into the exact generation prompt: the JSON is
#   the source of truth, no hand-written prompt in between
python3 tools/render_svg_from_json.py examples/icon-sets/geometry/medical.json out/
# ^ geometry JSON -> SVG outline + duotone, byte-identical to the shipped set.
# JSON is the single source for every format:
#   geometry JSON -> SVG outline / duotone (deterministic)
#   style JSON (shared block) -> flat-3D / frosted / neon / clay / blueprint prompt
#   rendered sheet -> per-icon transparent PNG cutouts
```

### Style presets

The JSON track ships five material presets — `flat-3d-resin` (flagship,
verified on all seven sets), `frosted-glass`, `dark-neon`, `clay-pastel`,
`blueprint-iso`. Swap the `shared` block, keep the silhouettes: see
[`docs/style-presets.md`](docs/style-presets.md).

## Case: NITELAH

Sun / crescent / sleep-mask state icons, each at 24 px and 16 px, plus the matching
3D render config — details and files below.

---

<img src="assets/aicon-maker.webp" alt="Aicon Maker graphite tile on a transparent background with cyan braces and a Bézier curve" width="144">

项目图标采用深石墨底座和青色符号，底座外保持透明。大括号代表 JSON 出图配置，中间带锚点的曲线代表可编辑 SVG。

为同一个图标需求交付两类成果。用 **ALTN SVG Design** 生成可编辑的界面图标，用 **JSON Icon Maker** 生成可复用的图像生成配置。

| 工作流 | 适用场景 | 交付物 |
| --- | --- | --- |
| [ALTN SVG Design](skills/altn-svg-design/SKILL.md) | 界面图标、矢量规范、像素尺寸适配 | 可编辑 SVG、尺寸与描边说明、可选预览 |
| [JSON Icon Maker](skills/instructions/SKILL.md) | 单枚图标或成套 3D、拟物图标的出图配置 | 单枚 `icon` 或成套 `icon_set` JSON |

## 看一个完整案例

### NITELAH · 可编辑的界面图标

太阳、月牙和眼罩分别表示起床、准备入睡和睡眠模式。每枚都有 24 px 母版和单独调整的 16 px 版。预览包含放大检视与深浅背景下的实际像素尺寸。

![NITELAH editable SVG icons at 24 and 16 px on light and dark backgrounds](examples/nitelah/svg-preview.png)

- [24 px SVG 母版](skills/altn-svg-design/assets/nitelah/24px) · [16 px SVG 版](skills/altn-svg-design/assets/nitelah/16px)
- 24 px 使用 2 px 线宽，16 px 使用 1.5 px 线宽。16 px 的太阳减少光线，眼罩省去眼睑线。SVG 使用 `currentColor` 跟随界面颜色。

### NITELAH · 成套出图配置

同样的三个状态用于产品介绍图。图标共用画布、视角、材质和光照，逐枚描述轮廓和配色。样张用于比较成套效果。图像生成器按其支持的输入格式接收配置或根据配置编写的提示。

![NITELAH 3D concept preview with a warm sun, periwinkle crescent and plum sleep mask](examples/nitelah/3d-preview.webp)

- [这张样图的配置](examples/nitelah/render-config.json) · [原始 NITELAH 图标组](skills/instructions/examples/nitelah-sleep.json)
- [单枚太阳 JSON](skills/instructions/examples/sun.json) · [JSON Schema](skills/instructions/references/icon-config.schema.json)
- 单枚使用 `{"icon": {...}}`。成套使用 `{"icon_set": {"name":"…", "shared":{...}, "icons":[...]}}`。逐枚生成时，把对应图标的字段与 `shared` 合并后放进 `icon`。

## 如何使用

### 直接使用示例

打开上面的 SVG 目录，将文件导入 Figma 或直接用于网页和应用界面。出图时，打开 JSON 示例并按 [JSON Schema](skills/instructions/references/icon-config.schema.json) 核对配置。若你的图像生成器接收文本提示，将轮廓、色彩、材质和光照字段转为提示。

### 在 Codex 项目中安装

下载或克隆仓库，将下列命令中的首行路径替换为你的下载位置。先进入需要使用这两个 Skill 的目标项目。如目标目录已存在，先检查现有版本再决定是否替换。

```sh
icon_maker_source=/absolute/path/to/archintera-aicon-maker
mkdir -p .agents/skills
cp -R "$icon_maker_source/skills/altn-svg-design" .agents/skills/
cp -R "$icon_maker_source/skills/instructions" .agents/skills/
```

在目标项目开启新会话，选择 **ALTN SVG Design** 或 **ArchIntera Icon Maker**，也可以直接用明确的交付要求发任务。

- **SVG**「为 NITELAH 制作起床、准备入睡、睡眠模式三枚界面图标。交付 24 px 和 16 px 的可编辑 SVG，并附深浅背景预览。」
- **JSON**「为同一组三枚图标输出 `icon_set` JSON。共用正视正交视角、哑光树脂、右上柔光和透明背景。」
- **两种都要**「先做 16 px 和 24 px SVG，再按确认的轮廓与配色输出一份 3D 图标组出图配置。」

安装目录参考 [OpenAI Codex 安装说明](https://developers.openai.com/api/reference/cli#use-the-cli-from-a-coding-agent)。

## English quick start

**ALTN SVG Design** produces editable vector icons. Open the [24 px](skills/altn-svg-design/assets/nitelah/24px) and [16 px](skills/altn-svg-design/assets/nitelah/16px) examples for size-specific artwork. **JSON Icon Maker** produces reusable settings for image generators. Use the [single-icon example](skills/instructions/examples/sun.json), [NITELAH render configuration](examples/nitelah/render-config.json), and [JSON Schema](skills/instructions/references/icon-config.schema.json) to start a set.

To use the workflows in Codex, copy both skill directories into the target project's `.agents/skills/` as shown above and open a new session. Ask for editable SVGs, image-generation JSON, or both for the same icon set.
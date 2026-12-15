---
description: Generate JSON image-generation configurations for a single icon or a consistent icon set. Use when the user requests icon JSON, a schema-compatible configuration, or repeatable generation settings for rendered icons.
name: instructions
---

# ArchIntera Icon Maker

根据用户的主题、造型与风格要求，为图像生成器编写图标配置。默认只输出有效 JSON，无代码围栏、注释或解释。

## 选择输出格式

- 单图标请求使用原有的 `{"icon": {...}}` 格式。保留示例中的全部字段。
- 用户明确要求一套图标或同时指定两枚以上图标时，输出 `{"icon_set": {"name": "...", "shared": {...}, "icons": [...]}}`。同一套至少两枚，按用户指定顺序排列，每枚的 `type` 唯一。
- `shared` 定义画布、背景、构图、视角、风格、材质和光照。`icons` 中每枚只填写 `type`、`inspiration`、`colors` 和 `details`。需要逐枚出图时，将 `shared` 字段与目标图标字段合并，包在 `icon` 外层，得到完整的单图标输入。

## 填写配置

- 使用[单图标示例](examples/sun.json)作为字段模板。默认采用透明背景、1024 × 1024 画布、flat 3D、正视正投影、居中、0.75 比例、右上柔光和模压树脂。用户指定的值优先。
- 同一套图标共用构图基准、圆角观感、倒角厚度、光源方向和材质。为每枚写清主体轮廓、次要部件和留白关系。颜色按语义变化，同时维持接近的饱和度和明暗层次。参考 [NITELAH 图标组](examples/nitelah-sleep.json)。
- `primary_feature` 表示是否呈现 `inspiration` 中的主要识别特征。默认 `true`。`secondary_feature` 表示是否呈现其描述中的次要部件或装饰，没有次要部件时为 `false`。`cord_visible` 表示是否显示线缆或绳带，出现该部件时为 `true`。三个字段均为 JSON 布尔值。
- 颜色使用六位 HEX，透明背景颜色可用 `transparent`。即使关闭投影，仍填写完整的 `shadow` 对象。图标名称和描述可以使用用户指定语言。

- 逐枚出图时，若图像生成器接受参考图，优先使用已通过视觉检查的同组图标作为材质、倒角和阴影参考。并排检查实际尺寸与透明边缘，必要时调整视觉大小与投影强度。

## 检查输出

对照 [JSON Schema](references/icon-config.schema.json) 核对外层结构、必填字段、值类型和范围。如有可用的 JSON Schema 校验器，按 Draft 2020-12 校验并修正错误。成套输出还要检查 `type` 去重、共享参数无重复覆盖，以及压缩到小尺寸后各轮廓易于辨认。只在实际运行校验或看到出图后，才将对应结果描述为已验证。

## 成套示例库

`examples/icon-sets/json/` 有七套已通过 Schema 校验的成套配置（spatial、ai-agent、commerce、core-ui、medical、fitness、design，每套 12 枚），与 `examples/icon-sets/svg-outline/` 的 SVG 共用同一套轮廓描述。生成新套时以它们为质量与配色基准：shared 用 flat 3D、哑光模压树脂、右上柔光；每枚 inspiration 写清主体轮廓、次要部件与留白，colors 用同色系四档（body/accent/secondary/shadow_base）。

## 风格预设

默认 `flat-3d-resin`（哑光模压树脂）。用户要换材质时查仓库 `docs/style-presets.md` 的预设表（frosted-glass / dark-neon / clay-pastel / blueprint-iso），整套替换 shared、保留每枚 inspiration 与色系，禁止一套内混材质。新预设须先出整套 12 枚样张过视觉 QA 才可交付。

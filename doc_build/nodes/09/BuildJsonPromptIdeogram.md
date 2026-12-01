> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 构建 JSON 提示（Ideogram）（BuildJsonPromptIdeogram）

<div class="node-meta"><code>BuildJsonPromptIdeogram</code><span>text</span><span>角色：功能节点</span></div>

此节点构建一个结构化的 JSON 提示词，专为 Ideogram 4 图像生成模型格式化。它将您的文本指令、风格偏好和调色板组织成模型所需的 JSON 结构。

## 参数

| 参数                       | 类型                    | 默认 / 范围 | 说明           |
| ------------------------ | --------------------- | ------- | ------------ |
| `element`                | ARRAY                 | —（连线输入） | —            |
| `high_level_description` | STRING                | 多行文本    | —            |
| `background`             | STRING                | 多行文本    | —            |
| `style`                  | COMFY_DYNAMICCOMBO_V3 | —（连线输入） | —            |
| `aesthetics`             | STRING                | 文本      | —            |
| `lighting`               | STRING                | 文本      | —            |
| `medium`                 | STRING                | 文本      | —            |
| `color_palette`          | COLORS                | —（连线输入） | 支持十六进制或预设色名。 |

## 输出

| 输出     | 类型   | 说明   |
| ------ | ---- | ---- |
| prompt | DICT | DICT |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：上游由 同类型上游 提供 `element`，输出 `prompt`（DICT） 交给 同类型下游。

## 使用案例

从 `element`、`high_level_description`（多行文本）、`background`（多行文本） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 DICT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![BuildJsonPromptIdeogram 端口与连线示意](/svg/BuildJsonPromptIdeogram.svg)

## 同类节点

[保存文本](/nodes/09/SaveText.md) · [文本前添加](/nodes/09/AddTextPrefix.md) · [文本后添加](/nodes/09/AddTextSuffix.md) · [大小写转换器](/nodes/09/CaseConverter.md) · [数组转字符串](/nodes/09/ConvertArrayToString.md) · [字典转字符串](/nodes/09/ConvertDictionaryToString.md) · [从JSON提取字符串](/nodes/09/JsonExtractString.md) · [融合文本序列](/nodes/09/MergeTextLists.md) · [正则表达式提取](/nodes/09/RegexExtract.md) · [正则表达式匹配](/nodes/09/RegexMatch.md) · [正则表达式替换](/nodes/09/RegexReplace.md) · [替换文本](/nodes/09/ReplaceText.md)

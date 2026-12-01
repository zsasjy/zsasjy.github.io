> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存文本（SaveText）

<div class="node-meta"><code>SaveText</code><span>text</span><span>角色：输出落盘</span><span class="star">★ 常用节点</span></div>

Save Text 节点将文本内容写入输出目录中的文件。它支持以 .txt、.csv、.md 或 .json 格式保存，并在提供有效 JSON 时自动进行 JSON 美化打印。

## 参数

| 参数                | 类型     | 默认 / 范围         | 说明                                                                         |
| ----------------- | ------ | --------------- | -------------------------------------------------------------------------- |
| `text`            | STRING | 文本              | 保存到文件的原始文本内容                                                               |
| `filename_prefix` | STRING | 文本              | 输出文件名的前缀。会自动附加一个 5 位计数器，以防止覆盖现有文件（默认："ComfyUI"）。                           |
| `format`          | COMBO  | txt、csv、md、json | 保存文本所用的文件格式（默认："txt"）。选择 "json" 时，有效的 JSON 文本会以 2 个空格缩进进行美化打印；否则，文本将按原样保存。 |

## 输出

| 输出   | 类型     | 说明 |
| ---- | ------ | -- |
| text | STRING | 文本 |

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：—（终点）
- **接线**：把 `text` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

从 `text`（文本）、`filename_prefix`（ComfyUI）、`format`（txt） 开始填就能跑起来。典型上游是 `VAEDecode`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![SaveText 端口与连线示意](/svg/SaveText.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[文本前添加](/nodes/09/AddTextPrefix.md) · [文本后添加](/nodes/09/AddTextSuffix.md) · [构建 JSON 提示（Ideogram）](/nodes/09/BuildJsonPromptIdeogram.md) · [大小写转换器](/nodes/09/CaseConverter.md) · [数组转字符串](/nodes/09/ConvertArrayToString.md) · [字典转字符串](/nodes/09/ConvertDictionaryToString.md) · [从JSON提取字符串](/nodes/09/JsonExtractString.md) · [融合文本序列](/nodes/09/MergeTextLists.md) · [正则表达式提取](/nodes/09/RegexExtract.md) · [正则表达式匹配](/nodes/09/RegexMatch.md) · [正则表达式替换](/nodes/09/RegexReplace.md) · [替换文本](/nodes/09/ReplaceText.md)

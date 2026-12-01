> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 正则表达式匹配（RegexMatch）

<div class="node-meta"><code>RegexMatch</code><span>text</span><span>角色：逻辑</span></div>

RegexMatch 节点用于检查文本字符串是否包含与给定正则表达式模式匹配的内容。它会搜索输入字符串，并返回一个简单的"是/否"结果，指示该模式是否在文本中的任何位置被找到。您可以通过启用不区分大小写匹配或多行模式等选项来调整搜索方式。

## 参数

| 参数                 | 类型           | 默认 / 范围      | 说明      |
| ------------------ | ------------ | ------------ | ------- |
| `string`           | STRING       | 多行文本         | 文本输入。   |
| `regex_pattern`    | STRING       | 多行文本         | 支持分组捕获。 |
| `case_insensitive` | BOOLEAN · 布尔 | true / false | —       |
| `multiline`        | BOOLEAN · 布尔 | true / false | —       |
| `dotall`           | BOOLEAN · 布尔 | true / false | —       |

## 输出

| 输出      | 类型      | 说明 |
| ------- | ------- | -- |
| matches | BOOLEAN | 布尔 |

## 怎么接

- **上游**：ComfySwitchNode / 比较结果
- **下游**：ComfyAndNode / 开关类节点的布尔口
- **接线**：输出布尔值，接到开关类节点或 ComfySwitchNode 的条件口，用来做分支与开关。

## 使用案例

从 `string`（多行文本）、`regex_pattern`（多行文本）、`case_insensitive`（True） 开始填就能跑起来。典型接法：`ComfySwitchNode` → 本节点 → `ComfyAndNode`。输出类型是 BOOLEAN，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![RegexMatch 端口与连线示意](/svg/RegexMatch.svg)

## 同类节点

[保存文本](/nodes/09/SaveText.md) · [文本前添加](/nodes/09/AddTextPrefix.md) · [文本后添加](/nodes/09/AddTextSuffix.md) · [构建 JSON 提示（Ideogram）](/nodes/09/BuildJsonPromptIdeogram.md) · [大小写转换器](/nodes/09/CaseConverter.md) · [数组转字符串](/nodes/09/ConvertArrayToString.md) · [字典转字符串](/nodes/09/ConvertDictionaryToString.md) · [从JSON提取字符串](/nodes/09/JsonExtractString.md) · [融合文本序列](/nodes/09/MergeTextLists.md) · [正则表达式提取](/nodes/09/RegexExtract.md) · [正则表达式替换](/nodes/09/RegexReplace.md) · [替换文本](/nodes/09/ReplaceText.md)

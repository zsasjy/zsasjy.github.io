> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 比较（StringCompare）

<div class="node-meta"><code>StringCompare</code><span>text</span><span>角色：逻辑</span></div>

StringCompare节点使用不同的比较方法来比较两个文本字符串。它可以检查一个字符串是否以另一个字符串开头、结尾，或者两个字符串是否完全相等。比较时可以区分或忽略字母大小写。

## 参数

| 参数               | 类型           | 默认 / 范围                     | 说明    |
| ---------------- | ------------ | --------------------------- | ----- |
| `string_a`       | STRING       | 多行文本                        | 文本输入。 |
| `string_b`       | STRING       | 多行文本                        | 文本输入。 |
| `mode`           | COMBO        | Starts With、Ends With、Equal | —     |
| `case_sensitive` | BOOLEAN · 布尔 | true / false                | —     |

## 输出

| 输出      | 类型      | 说明 |
| ------- | ------- | -- |
| BOOLEAN | BOOLEAN | 布尔 |

## 怎么接

- **上游**：ComfySwitchNode / 比较结果
- **下游**：ComfyAndNode / 开关类节点的布尔口
- **接线**：输出布尔值，接到开关类节点或 ComfySwitchNode 的条件口，用来做分支与开关。

## 使用案例

从 `string_a`（多行文本）、`string_b`（多行文本）、`mode`（Starts With、Ends With、Equal） 开始填就能跑起来。典型接法：`ComfySwitchNode` → 本节点 → `ComfyAndNode`。输出类型是 BOOLEAN，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![StringCompare 端口与连线示意](/svg/StringCompare.svg)

## 同类节点

[保存文本](/nodes/09/SaveText.md) · [文本前添加](/nodes/09/AddTextPrefix.md) · [文本后添加](/nodes/09/AddTextSuffix.md) · [构建 JSON 提示（Ideogram）](/nodes/09/BuildJsonPromptIdeogram.md) · [大小写转换器](/nodes/09/CaseConverter.md) · [数组转字符串](/nodes/09/ConvertArrayToString.md) · [字典转字符串](/nodes/09/ConvertDictionaryToString.md) · [从JSON提取字符串](/nodes/09/JsonExtractString.md) · [融合文本序列](/nodes/09/MergeTextLists.md) · [正则表达式提取](/nodes/09/RegexExtract.md) · [正则表达式匹配](/nodes/09/RegexMatch.md) · [正则表达式替换](/nodes/09/RegexReplace.md)

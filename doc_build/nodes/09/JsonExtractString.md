> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 从JSON提取字符串（JsonExtractString）

<div class="node-meta"><code>JsonExtractString</code><span>text</span><span>角色：文本工具</span></div>

JsonExtractString 节点会扫描文本字符串中的第一个有效 JSON 对象，并提取与指定键关联的值，再将其转换为字符串。JSON 对象之前或之后的任何文本都会被忽略，因此该节点也适用于 Markdown 代码块，以及将 JSON 包裹在额外文字中的模型回复。如果未找到有效 JSON 对象、未找到该键，或值为 null，则该节点返回空字符串。

## 参数

| 参数            | 类型     | 默认 / 范围 | 说明                                                     |
| ------------- | ------ | ------- | ------------------------------------------------------ |
| `json_string` | STRING | 多行文本    | 要搜索 JSON 对象的文本。此字段支持多行输入，并且可以包含周围的说明文字或 Markdown 代码围栏。 |
| `key`         | STRING | 文本      | 要从 JSON 对象中提取其值的特定键。此字段仅支持单行输入。                        |

## 输出

| 输出     | 类型     | 说明 |
| ------ | ------ | -- |
| STRING | STRING | 文本 |

## 怎么接

- **上游**：PrimitiveString / 上一级文本节点
- **下游**：CLIPTextEncode.text / SaveText / 其他文本节点
- **接线**：纯文本处理：上游接 PrimitiveString 或上一级文本节点，输出接 CLIPTextEncode 的 `text`、SaveText 或文件名参数，用来批量生成/改写提示词。

## 使用案例

从 `json_string`（多行文本）、`key`（文本） 开始填就能跑起来。典型接法：`PrimitiveString` → 本节点 → `CLIPTextEncode.text`。输出类型是 STRING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![JsonExtractString 端口与连线示意](/svg/JsonExtractString.svg)

## 同类节点

[保存文本](/nodes/09/SaveText.md) · [文本前添加](/nodes/09/AddTextPrefix.md) · [文本后添加](/nodes/09/AddTextSuffix.md) · [构建 JSON 提示（Ideogram）](/nodes/09/BuildJsonPromptIdeogram.md) · [大小写转换器](/nodes/09/CaseConverter.md) · [数组转字符串](/nodes/09/ConvertArrayToString.md) · [字典转字符串](/nodes/09/ConvertDictionaryToString.md) · [融合文本序列](/nodes/09/MergeTextLists.md) · [正则表达式提取](/nodes/09/RegexExtract.md) · [正则表达式匹配](/nodes/09/RegexMatch.md) · [正则表达式替换](/nodes/09/RegexReplace.md) · [替换文本](/nodes/09/ReplaceText.md)

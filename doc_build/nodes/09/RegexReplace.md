> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 正则表达式替换（RegexReplace）

<div class="node-meta"><code>RegexReplace</code><span>text</span><span>角色：文本工具</span></div>

RegexReplace 节点使用正则表达式模式在字符串中查找和替换文本。它允许您搜索文本模式并将其替换为新文本，并提供选项来控制模式匹配的工作方式，包括大小写敏感性、多行匹配以及限制替换次数。

## 参数

| 参数                     | 类型           | 默认 / 范围      | 说明       |
| ---------------------- | ------------ | ------------ | -------- |
| `string`               | STRING       | 多行文本         | 文本输入。    |
| `regex_pattern`        | STRING       | 多行文本         | 支持分组捕获。  |
| `replace`              | STRING       | 多行文本         | —        |
| `case_insensitive`（选填） | BOOLEAN · 布尔 | true / false | —        |
| `multiline`（选填）        | BOOLEAN · 布尔 | true / false | —        |
| `dotall`（选填）           | BOOLEAN · 布尔 | true / false | —        |
| `count`（选填）            | INT          | 0 \~ 100     | 元素或循环次数。 |

## 输出

| 输出     | 类型     | 说明 |
| ------ | ------ | -- |
| STRING | STRING | 文本 |

## 怎么接

- **上游**：PrimitiveString / 上一级文本节点
- **下游**：CLIPTextEncode.text / SaveText / 其他文本节点
- **接线**：纯文本处理：上游接 PrimitiveString 或上一级文本节点，输出接 CLIPTextEncode 的 `text`、SaveText 或文件名参数，用来批量生成/改写提示词。

## 使用案例

从 `string`（多行文本）、`regex_pattern`（多行文本）、`replace`（多行文本） 开始填就能跑起来。典型接法：`PrimitiveString` → 本节点 → `CLIPTextEncode.text`。输出类型是 STRING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![RegexReplace 端口与连线示意](/svg/RegexReplace.svg)

## 同类节点

[保存文本](/nodes/09/SaveText.md) · [文本前添加](/nodes/09/AddTextPrefix.md) · [文本后添加](/nodes/09/AddTextSuffix.md) · [构建 JSON 提示（Ideogram）](/nodes/09/BuildJsonPromptIdeogram.md) · [大小写转换器](/nodes/09/CaseConverter.md) · [数组转字符串](/nodes/09/ConvertArrayToString.md) · [字典转字符串](/nodes/09/ConvertDictionaryToString.md) · [从JSON提取字符串](/nodes/09/JsonExtractString.md) · [融合文本序列](/nodes/09/MergeTextLists.md) · [正则表达式提取](/nodes/09/RegexExtract.md) · [正则表达式匹配](/nodes/09/RegexMatch.md) · [替换文本](/nodes/09/ReplaceText.md)

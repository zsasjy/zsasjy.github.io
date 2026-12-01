> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 格式化文本（StringFormat）

<div class="node-meta"><code>StringFormat</code><span>text</span><span>角色：文本工具</span></div>

此节点使用 Python 的字符串格式化方法对文本进行格式化。它类似于一个模板，您可以定义一个包含占位符的文本模式，然后提供值来填充这些占位符。它支持 Python 的所有格式化选项和功能。

## 参数

| 参数         | 类型                | 默认 / 范围 | 说明                                         |
| ---------- | ----------------- | ------- | ------------------------------------------ |
| `values`   | COMFY_AUTOGROW_V3 | —（连线输入） | 用于提供值以填充格式字符串中占位符的动态输入。可根据需要添加多个值输入。       |
| `f_string` | STRING            | 多行文本    | 包含占位符的格式字符串模板（默认值：`&#123;a&#125;`）。支持多行输入。 |

## 输出

| 输出     | 类型     | 说明 |
| ------ | ------ | -- |
| STRING | STRING | 文本 |

## 怎么接

- **上游**：PrimitiveString / 上一级文本节点
- **下游**：CLIPTextEncode.text / SaveText / 其他文本节点
- **接线**：纯文本处理：上游接 PrimitiveString 或上一级文本节点，输出接 CLIPTextEncode 的 `text`、SaveText 或文件名参数，用来批量生成/改写提示词。

## 使用案例

从 `values`、`f_string`（\{a}） 开始填就能跑起来。典型接法：`PrimitiveString` → 本节点 → `CLIPTextEncode.text`。输出类型是 STRING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![StringFormat 端口与连线示意](/svg/StringFormat.svg)

## 同类节点

[保存文本](/nodes/09/SaveText.md) · [文本前添加](/nodes/09/AddTextPrefix.md) · [文本后添加](/nodes/09/AddTextSuffix.md) · [构建 JSON 提示（Ideogram）](/nodes/09/BuildJsonPromptIdeogram.md) · [大小写转换器](/nodes/09/CaseConverter.md) · [数组转字符串](/nodes/09/ConvertArrayToString.md) · [字典转字符串](/nodes/09/ConvertDictionaryToString.md) · [从JSON提取字符串](/nodes/09/JsonExtractString.md) · [融合文本序列](/nodes/09/MergeTextLists.md) · [正则表达式提取](/nodes/09/RegexExtract.md) · [正则表达式匹配](/nodes/09/RegexMatch.md) · [正则表达式替换](/nodes/09/RegexReplace.md)

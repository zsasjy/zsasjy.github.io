> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 替换（StringReplace）

<div class="node-meta"><code>StringReplace</code><span>text</span><span>角色：文本工具</span></div>

StringReplace 节点对输入字符串执行文本替换操作。它会在输入文本中搜索指定的子字符串，并将所有匹配项替换为另一个子字符串。此节点返回完成所有替换后的修改字符串。

## 参数

| 参数        | 类型     | 默认 / 范围 | 说明    |
| --------- | ------ | ------- | ----- |
| `string`  | STRING | 多行文本    | 文本输入。 |
| `find`    | STRING | 多行文本    | —     |
| `replace` | STRING | 多行文本    | —     |

## 输出

| 输出     | 类型     | 说明 |
| ------ | ------ | -- |
| STRING | STRING | 文本 |

## 怎么接

- **上游**：PrimitiveString / 上一级文本节点
- **下游**：CLIPTextEncode.text / SaveText / 其他文本节点
- **接线**：纯文本处理：上游接 PrimitiveString 或上一级文本节点，输出接 CLIPTextEncode 的 `text`、SaveText 或文件名参数，用来批量生成/改写提示词。

## 使用案例

从 `string`（多行文本）、`find`（多行文本）、`replace`（多行文本） 开始填就能跑起来。典型接法：`PrimitiveString` → 本节点 → `CLIPTextEncode.text`。输出类型是 STRING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![StringReplace 端口与连线示意](/svg/StringReplace.svg)

## 同类节点

[保存文本](/nodes/09/SaveText.md) · [文本前添加](/nodes/09/AddTextPrefix.md) · [文本后添加](/nodes/09/AddTextSuffix.md) · [构建 JSON 提示（Ideogram）](/nodes/09/BuildJsonPromptIdeogram.md) · [大小写转换器](/nodes/09/CaseConverter.md) · [数组转字符串](/nodes/09/ConvertArrayToString.md) · [字典转字符串](/nodes/09/ConvertDictionaryToString.md) · [从JSON提取字符串](/nodes/09/JsonExtractString.md) · [融合文本序列](/nodes/09/MergeTextLists.md) · [正则表达式提取](/nodes/09/RegexExtract.md) · [正则表达式匹配](/nodes/09/RegexMatch.md) · [正则表达式替换](/nodes/09/RegexReplace.md)

> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 09 文本

文本节点看起来不起眼，却是批量生产提示词的枢纽：拼接、替换、正则、截取、大小写，配合 Primitive 节点就能把「手工改词」变成「流水线生成」。

## 本章节点分布

| 分类     | 中文名 | 节点数 |
| ------ | --- | --- |
| `text` | 文本  | 28  |

## 节点清单

### 文本

<span class="catpath">`text` · 28 个</span>

| 节点                                                                                                    | 角色   | 参数 | 输出              |
| ----------------------------------------------------------------------------------------------------- | ---- | -- | --------------- |
| [文本前添加](/nodes/09/AddTextPrefix.md)<br/><code>AddTextPrefix</code>                                    | 文本工具 | 2  | STRING          |
| [文本后添加](/nodes/09/AddTextSuffix.md)<br/><code>AddTextSuffix</code>                                    | 文本工具 | 2  | STRING          |
| [构建 JSON 提示（Ideogram）](/nodes/09/BuildJsonPromptIdeogram.md)<br/><code>BuildJsonPromptIdeogram</code> | 功能节点 | 8  | DICT            |
| [大小写转换器](/nodes/09/CaseConverter.md)<br/><code>CaseConverter</code>                                   | 文本工具 | 2  | STRING          |
| [数组转字符串](/nodes/09/ConvertArrayToString.md)<br/><code>ConvertArrayToString</code>                     | 文本工具 | 2  | STRING          |
| [字典转字符串](/nodes/09/ConvertDictionaryToString.md)<br/><code>ConvertDictionaryToString</code>           | 文本工具 | 2  | STRING          |
| [从JSON提取字符串](/nodes/09/JsonExtractString.md)<br/><code>JsonExtractString</code>                       | 文本工具 | 2  | STRING          |
| [融合文本序列](/nodes/09/MergeTextLists.md)<br/><code>MergeTextLists</code>                                 | 文本工具 | 1  | STRING          |
| [正则表达式提取](/nodes/09/RegexExtract.md)<br/><code>RegexExtract</code>                                    | 文本工具 | 7  | STRING          |
| [正则表达式匹配](/nodes/09/RegexMatch.md)<br/><code>RegexMatch</code>                                        | 逻辑   | 5  | BOOLEAN         |
| [正则表达式替换](/nodes/09/RegexReplace.md)<br/><code>RegexReplace</code>                                    | 文本工具 | 7  | STRING          |
| [替换文本](/nodes/09/ReplaceText.md)<br/><code>ReplaceText</code>                                         | 文本工具 | 3  | STRING          |
| [保存文本](/nodes/09/SaveText.md) ★<br/><code>SaveText</code>                                             | 输出落盘 | 3  | STRING          |
| [比较](/nodes/09/StringCompare.md)<br/><code>StringCompare</code>                                       | 逻辑   | 4  | BOOLEAN         |
| [连接](/nodes/09/StringConcatenate.md)<br/><code>StringConcatenate</code>                               | 文本工具 | 3  | STRING          |
| [包含](/nodes/09/StringContains.md)<br/><code>StringContains</code>                                     | 逻辑   | 3  | BOOLEAN         |
| [格式化文本](/nodes/09/StringFormat.md)<br/><code>StringFormat</code>                                      | 文本工具 | 2  | STRING          |
| [长度](/nodes/09/StringLength.md)<br/><code>StringLength</code>                                         | 数值读取 | 1  | INT             |
| [替换](/nodes/09/StringReplace.md)<br/><code>StringReplace</code>                                       | 文本工具 | 3  | STRING          |
| [子字符串](/nodes/09/StringSubstring.md)<br/><code>StringSubstring</code>                                 | 文本工具 | 3  | STRING          |
| [修剪](/nodes/09/StringTrim.md)<br/><code>StringTrim</code>                                             | 文本工具 | 2  | STRING          |
| [清理空字符](/nodes/09/StripWhitespace.md)<br/><code>StripWhitespace</code>                                | 文本工具 | 1  | STRING          |
| [TextGenerate](/nodes/09/TextGenerate.md)<br/><code>TextGenerate</code>                               | 文本工具 | 11 | STRING / STRING |
| [TextGenerateLTX2Prompt](/nodes/09/TextGenerateLTX2Prompt.md)<br/><code>TextGenerateLTX2Prompt</code> | 文本工具 | 11 | STRING / STRING |
| [绘制文字覆盖](/nodes/09/TextOverlay.md)<br/><code>TextOverlay</code>                                       | 图像处理 | 7  | IMAGE           |
| [文本半角](/nodes/09/TextToLowercase.md)<br/><code>TextToLowercase</code>                                 | 文本工具 | 1  | STRING          |
| [文本全角](/nodes/09/TextToUppercase.md)<br/><code>TextToUppercase</code>                                 | 文本工具 | 1  | STRING          |
| [截断文本](/nodes/09/TruncateText.md)<br/><code>TruncateText</code>                                       | 文本工具 | 2  | STRING          |

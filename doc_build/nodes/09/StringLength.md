> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 长度（StringLength）

<div class="node-meta"><code>StringLength</code><span>text</span><span>角色：数值读取</span></div>

StringLength 节点用于计算文本字符串中的字符数。它接受任意文本输入，并返回字符总数，包括空格和标点符号。这对于测量文本长度或验证字符串大小要求非常有用。

## 参数

| 参数       | 类型     | 默认 / 范围 | 说明    |
| -------- | ------ | ------- | ----- |
| `string` | STRING | 多行文本    | 文本输入。 |

## 输出

| 输出     | 类型  | 说明 |
| ------ | --- | -- |
| length | INT | 整数 |

## 怎么接

- **上游**：图像/潜空间/视频数据
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `string`（多行文本） 开始填就能跑起来。典型接法：`图像` → 本节点 → `任何 INT 参数口`。输出类型是 INT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![StringLength 端口与连线示意](/svg/StringLength.svg)

## 同类节点

[保存文本](/nodes/09/SaveText.md) · [文本前添加](/nodes/09/AddTextPrefix.md) · [文本后添加](/nodes/09/AddTextSuffix.md) · [构建 JSON 提示（Ideogram）](/nodes/09/BuildJsonPromptIdeogram.md) · [大小写转换器](/nodes/09/CaseConverter.md) · [数组转字符串](/nodes/09/ConvertArrayToString.md) · [字典转字符串](/nodes/09/ConvertDictionaryToString.md) · [从JSON提取字符串](/nodes/09/JsonExtractString.md) · [融合文本序列](/nodes/09/MergeTextLists.md) · [正则表达式提取](/nodes/09/RegexExtract.md) · [正则表达式匹配](/nodes/09/RegexMatch.md) · [正则表达式替换](/nodes/09/RegexReplace.md)

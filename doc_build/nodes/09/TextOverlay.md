> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 绘制文字覆盖（TextOverlay）

<div class="node-meta"><code>TextOverlay</code><span>text</span><span>角色：图像处理</span></div>

此节点在图像或一批图像上绘制文本。它使用可配置的字体大小、颜色、垂直位置、水平对齐方式以及可选的黑色轮廓创建文本叠加层，然后将叠加层与原始图像像素合成。

## 参数

| 参数          | 类型           | 默认 / 范围            | 说明                     |
| ----------- | ------------ | ------------------ | ---------------------- |
| `images`    | IMAGE · 图像   | —（连线输入）            | 已合成文本叠加层的输入图像          |
| `text`      | STRING       | 多行文本               | 要叠加的文字内容。              |
| `font_size` | FLOAT        | 0.5 \~ 50.0，步长 0.5 | 文字像素高度。                |
| `color`     | COLOR        | —（连线输入）            | 支持十六进制或预设色名。           |
| `position`  | COMBO        | top、bottom         | 文字或元素放置方位。             |
| `align`     | COMBO        | left、center、right  | left / center / right。 |
| `outline`   | BOOLEAN · 布尔 | true / false       | —                      |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`text`（多行文本）、`font_size`（5.0） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![TextOverlay 端口与连线示意](/svg/TextOverlay.svg)

## 同类节点

[保存文本](/nodes/09/SaveText.md) · [文本前添加](/nodes/09/AddTextPrefix.md) · [文本后添加](/nodes/09/AddTextSuffix.md) · [构建 JSON 提示（Ideogram）](/nodes/09/BuildJsonPromptIdeogram.md) · [大小写转换器](/nodes/09/CaseConverter.md) · [数组转字符串](/nodes/09/ConvertArrayToString.md) · [字典转字符串](/nodes/09/ConvertDictionaryToString.md) · [从JSON提取字符串](/nodes/09/JsonExtractString.md) · [融合文本序列](/nodes/09/MergeTextLists.md) · [正则表达式提取](/nodes/09/RegexExtract.md) · [正则表达式匹配](/nodes/09/RegexMatch.md) · [正则表达式替换](/nodes/09/RegexReplace.md)

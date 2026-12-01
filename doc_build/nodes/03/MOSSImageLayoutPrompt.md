> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# MOSS 布局提示词（MOSSImageLayoutPrompt）

<div class="node-meta"><code>MOSSImageLayoutPrompt</code><span>model/conditioning/moss_image</span><span>角色：文本工具</span></div>

为 MOSS 图像模型构造带版面信息的提示词对象。

## 参数

| 参数                | 类型     | 默认 / 范围           | 说明                                           |
| ----------------- | ------ | ----------------- | -------------------------------------------- |
| `prompt`          | STRING | 多行文本              | 文本提示内容。                                      |
| `element`         | ARRAY  | —（连线输入）           | —                                            |
| `width`           | INT    | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`          | INT    | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `character_boxes` | STRING | 文本                | —                                            |

## 输出

| 输出     | 类型     | 说明 |
| ------ | ------ | -- |
| prompt | STRING | 文本 |

## 怎么接

- **上游**：PrimitiveString / 上一级文本节点
- **下游**：CLIPTextEncode.text / SaveText / 其他文本节点
- **接线**：纯文本处理：上游接 PrimitiveString 或上一级文本节点，输出接 CLIPTextEncode 的 `text`、SaveText 或文件名参数，用来批量生成/改写提示词。

## 使用案例

从 `prompt`（多行文本）、`element`、`width`（1024） 开始填就能跑起来。典型接法：`PrimitiveString` → 本节点 → `CLIPTextEncode.text`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![MOSSImageLayoutPrompt 端口与连线示意](/svg/MOSSImageLayoutPrompt.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

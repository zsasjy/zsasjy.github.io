> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV预处理（LTXVPreprocess）

<div class="node-meta"><code>LTXVPreprocess</code><span>video/preprocessors</span><span>角色：图像处理</span></div>

LTXVPreprocess 节点对图像应用压缩预处理。它接收输入图像，并使用指定的压缩级别进行处理，输出应用了压缩设置的已处理图像。

## 参数

| 参数                | 类型         | 默认 / 范围  | 说明                     |
| ----------------- | ---------- | -------- | ---------------------- |
| `image`           | IMAGE · 图像 | —（连线输入）  | RGB 图像输入；尺寸不一致会被缩放或裁切。 |
| `img_compression` | INT        | 0 \~ 100 | —                      |

## 输出

| 输出           | 类型    | 说明 |
| ------------ | ----- | -- |
| output_image | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`img_compression`（35） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVPreprocess 端口与连线示意](/svg/LTXVPreprocess.svg)

> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 分离图像Alpha（SplitImageWithAlpha）

<div class="node-meta"><code>SplitImageWithAlpha</code><span>image/compositing</span><span>角色：图像处理</span></div>

SplitImageWithAlpha 节点旨在分离图像的色彩和 Alpha 分量。它处理输入图像张量，提取 RGB 通道作为色彩分量，Alpha 通道作为透明度分量，从而方便需要对这些不同图像方面进行操作的任务。

## 参数

| 参数      | 类型         | 默认 / 范围 | 说明                     |
| ------- | ---------- | ------- | ---------------------- |
| `image` | IMAGE · 图像 | —（连线输入） | RGB 图像输入；尺寸不一致会被缩放或裁切。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |
| MASK  | MASK  | 遮罩 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SplitImageWithAlpha 端口与连线示意](/svg/SplitImageWithAlpha.svg)

## 同类节点

[合成图像（遮罩）](/nodes/06/ImageCompositeMasked.md) · [合并图像Alpha](/nodes/06/JoinImageWithAlpha.md) · [Porter-Duff图像合成](/nodes/06/PorterDuffImageComposite.md)

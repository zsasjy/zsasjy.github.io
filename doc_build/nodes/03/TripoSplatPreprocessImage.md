> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# TripoSplat 预处理图像（TripoSplatPreprocessImage）

<div class="node-meta"><code>TripoSplatPreprocessImage</code><span>model/conditioning/triposplat</span><span>角色：图像处理</span></div>

此节点将每个输入图像裁剪为黑色背景上的居中正方形，并添加填充以达到指定的输出大小。它旨在通过确保一致的正方形构图和可选的 alpha 遮罩腐蚀来防止边缘伪影，从而为 TripoSplat 3D 模型准备图像。

## 参数

| 参数             | 类型         | 默认 / 范围           | 说明                                                  |
| -------------- | ---------- | ----------------- | --------------------------------------------------- |
| `image`        | IMAGE · 图像 | —（连线输入）           | 预处理后的图像，裁剪为黑色背景上的居中正方形并带有填充，分辨率按所请求的 `size` 尺寸输出。   |
| `mask`         | MASK · 遮罩  | —（连线输入）           | 图像的 Alpha 遮罩，用于确定裁剪区域。                              |
| `erode_radius` | INT        | 0 \~ 16           | 在裁剪之前按此像素半径腐蚀 alpha 遮罩（避免边缘渗色）。默认值：1。设置为 0 可禁用腐蚀。   |
| `size`         | INT        | 256 \~ 4096，步长 16 | 正方形图像大小。模型在 1024 分辨率下训练；其他尺寸也可运行，但会偏离训练分布。默认值：1024。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| image | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`mask`、`erode_radius`（1） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 端口与连线示意

![TripoSplatPreprocessImage 端口与连线示意](/svg/TripoSplatPreprocessImage.svg)

## 实战提示

- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 同类节点

[TripoSplat 条件编码](/nodes/03/TripoSplatConditioning.md)

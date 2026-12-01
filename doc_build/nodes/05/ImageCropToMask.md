> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 按遮罩裁剪图像（ImageCropToMask）

<div class="node-meta"><code>ImageCropToMask</code><span>image/transform</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

裁剪图像到其掩码的边界框，在纯色背景上生成居中的主体。该节点将经过掩码的图像合成到所选背景上，并将结果调整为指定的输出尺寸，使其适用于需要固定分辨率下居中、无背景主体的 3D 管线。

## 参数

| 参数           | 类型         | 默认 / 范围            | 说明                                                                |
| ------------ | ---------- | ------------------ | ----------------------------------------------------------------- |
| `images`     | IMAGE · 图像 | —（连线输入）            | 裁剪后的合成图像（经过掩码的主体位于所选背景颜色之上），调整为 `width` x `height`。批次大小与输入图像批次匹配。 |
| `masks`      | MASK · 遮罩  | —（连线输入）            | —                                                                 |
| `width`      | INT        | 64 \~ 4096，步长 8    | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。                      |
| `height`     | INT        | 64 \~ 4096，步长 8    | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                              |
| `pad_factor` | FLOAT      | 1.0 \~ 2.0，步长 0.01 | 围绕掩码边界框的额外边距，以倍数表示。（默认：1.0）                                       |
| `grow_mask`  | INT        | -32 \~ 32          | 在裁剪前按此像素数扩展或收缩掩码。正值扩展掩码，负值收缩掩码。（默认：0）                             |
| `background` | COLOR      | —（连线输入）            | —                                                                 |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`masks`、`width`（1024） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![ImageCropToMask 端口与连线示意](/svg/ImageCropToMask.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[裁剪图像](/nodes/05/ImageCrop.md) · [图像翻转](/nodes/05/ImageFlip.md) · [外补画板](/nodes/05/ImagePadForOutpaint.md) · [图像旋转](/nodes/05/ImageRotate.md) · [图像拼接](/nodes/05/ImageStitch.md) · [裁剪图像（中心）](/nodes/05/CenterCropImages.md) · [CropByBBoxes](/nodes/05/CropByBBoxes.md) · [图像裁剪](/nodes/05/ImageCropV2.md) · [裁剪图像（随机）](/nodes/05/RandomCropImages.md) · [调整尺寸并填充图像](/nodes/05/ResizeAndPadImage.md) · [调整图像/掩码大小](/nodes/05/ResizeImageMaskNode.md) · [缩放图像（长边）](/nodes/05/ResizeImagesByLongerEdge.md)

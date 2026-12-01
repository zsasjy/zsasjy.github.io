> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 调整图像/掩码大小（ResizeImageMaskNode）

<div class="node-meta"><code>ResizeImageMaskNode</code><span>image/transform</span><span>角色：功能节点</span></div>

调整图像/遮罩节点提供了多种方法来更改输入图像或遮罩的尺寸。它可以通过倍数缩放、设置特定尺寸、匹配另一个输入的尺寸，或根据像素数量进行调整，并使用多种插值方法来保证质量。

## 参数

| 参数             | 类型                    | 默认 / 范围                                    | 说明          |
| -------------- | --------------------- | ------------------------------------------ | ----------- |
| `input`        | COMFY_MATCHTYPE_V3    | —（连线输入）                                    | 任意类型的输入值。   |
| `resize_type`  | COMFY_DYNAMICCOMBO_V3 | —（连线输入）                                    | 是否对输入做插值缩放。 |
| `scale_method` | COMBO                 | nearest-exact、bilinear、area、bicubic …共 5 项 | 整体缩放比例。     |

## 输出

| 输出      | 类型                 | 说明                 |
| ------- | ------------------ | ------------------ |
| resized | COMFY_MATCHTYPE_V3 | COMFY_MATCHTYPE_V3 |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：上游由 同类型上游 提供 `input`，输出 `resized`（COMFY_MATCHTYPE_V3） 交给 同类型下游。

## 使用案例

从 `input`、`resize_type`、`scale_method`（area） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 COMFY_MATCHTYPE_V3，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ResizeImageMaskNode 端口与连线示意](/svg/ResizeImageMaskNode.svg)

## 同类节点

[裁剪图像](/nodes/05/ImageCrop.md) · [按遮罩裁剪图像](/nodes/05/ImageCropToMask.md) · [图像翻转](/nodes/05/ImageFlip.md) · [外补画板](/nodes/05/ImagePadForOutpaint.md) · [图像旋转](/nodes/05/ImageRotate.md) · [图像拼接](/nodes/05/ImageStitch.md) · [裁剪图像（中心）](/nodes/05/CenterCropImages.md) · [CropByBBoxes](/nodes/05/CropByBBoxes.md) · [图像裁剪](/nodes/05/ImageCropV2.md) · [裁剪图像（随机）](/nodes/05/RandomCropImages.md) · [调整尺寸并填充图像](/nodes/05/ResizeAndPadImage.md) · [缩放图像（长边）](/nodes/05/ResizeImagesByLongerEdge.md)

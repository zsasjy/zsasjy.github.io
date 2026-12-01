> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像旋转（ImageRotate）

<div class="node-meta"><code>ImageRotate</code><span>image/transform</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

ImageRotate 节点可按指定角度旋转输入图像。它支持四种旋转选项：不旋转、顺时针旋转 90 度、旋转 180 度以及顺时针旋转 270 度。旋转操作通过高效的张量运算完成，可保持图像数据的完整性。

## 参数

| 参数         | 类型         | 默认 / 范围                                 | 说明                     |
| ---------- | ---------- | --------------------------------------- | ---------------------- |
| `image`    | IMAGE · 图像 | —（连线输入）                                 | RGB 图像输入；尺寸不一致会被缩放或裁切。 |
| `rotation` | COMBO      | none、90 degrees、180 degrees、270 degrees | 顺时针为正，单位度。             |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`rotation`（none、90 degrees、180 degrees、270 degrees） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageRotate 端口与连线示意](/svg/ImageRotate.svg)

## 同类节点

[裁剪图像](/nodes/05/ImageCrop.md) · [按遮罩裁剪图像](/nodes/05/ImageCropToMask.md) · [图像翻转](/nodes/05/ImageFlip.md) · [外补画板](/nodes/05/ImagePadForOutpaint.md) · [图像拼接](/nodes/05/ImageStitch.md) · [裁剪图像（中心）](/nodes/05/CenterCropImages.md) · [CropByBBoxes](/nodes/05/CropByBBoxes.md) · [图像裁剪](/nodes/05/ImageCropV2.md) · [裁剪图像（随机）](/nodes/05/RandomCropImages.md) · [调整尺寸并填充图像](/nodes/05/ResizeAndPadImage.md) · [调整图像/掩码大小](/nodes/05/ResizeImageMaskNode.md) · [缩放图像（长边）](/nodes/05/ResizeImagesByLongerEdge.md)

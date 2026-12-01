> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 外补画板（ImagePadForOutpaint）

<div class="node-meta"><code>ImagePadForOutpaint</code><span>image/transform</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

此节点专为外绘（outpainting）流程准备图像而设计，通过在图像周围添加填充区域来调整图像尺寸，确保与外绘算法兼容，从而便于在原始边界之外生成扩展的图像区域。

## 参数

| 参数           | 类型         | 默认 / 范围         | 说明                     |
| ------------ | ---------- | --------------- | ---------------------- |
| `image`      | IMAGE · 图像 | —（连线输入）         | RGB 图像输入；尺寸不一致会被缩放或裁切。 |
| `left`       | INT        | 0 \~ 16384，步长 8 | 向左侧扩展像素。               |
| `top`        | INT        | 0 \~ 16384，步长 8 | 向上侧扩展像素。               |
| `right`      | INT        | 0 \~ 16384，步长 8 | 向右侧扩展像素。               |
| `bottom`     | INT        | 0 \~ 16384，步长 8 | 向下侧扩展像素。               |
| `feathering` | INT        | 0 \~ 16384      | —                      |

## 输出

| 输出 | 类型    | 说明 |
| -- | ----- | -- |
| 图像 | IMAGE | 图像 |
| 遮罩 | MASK  | 遮罩 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`left`（0）、`top`（0） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImagePadForOutpaint 端口与连线示意](/svg/ImagePadForOutpaint.svg)

## 同类节点

[裁剪图像](/nodes/05/ImageCrop.md) · [按遮罩裁剪图像](/nodes/05/ImageCropToMask.md) · [图像翻转](/nodes/05/ImageFlip.md) · [图像旋转](/nodes/05/ImageRotate.md) · [图像拼接](/nodes/05/ImageStitch.md) · [裁剪图像（中心）](/nodes/05/CenterCropImages.md) · [CropByBBoxes](/nodes/05/CropByBBoxes.md) · [图像裁剪](/nodes/05/ImageCropV2.md) · [裁剪图像（随机）](/nodes/05/RandomCropImages.md) · [调整尺寸并填充图像](/nodes/05/ResizeAndPadImage.md) · [调整图像/掩码大小](/nodes/05/ResizeImageMaskNode.md) · [缩放图像（长边）](/nodes/05/ResizeImagesByLongerEdge.md)

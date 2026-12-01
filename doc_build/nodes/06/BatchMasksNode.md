> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 批量mask（BatchMasksNode）

<div class="node-meta"><code>BatchMasksNode</code><span>image/mask</span><span>角色：遮罩处理</span></div>

Batch Masks 节点将多个单独的掩码输入组合成一个批次。它接受可变数量的掩码输入，并将它们输出为单个批次掩码张量，从而允许在后续节点中对掩码进行批处理。如果输入掩码的尺寸不同，它们会自动调整大小以匹配第一个掩码的尺寸。

## 参数

| 参数      | 类型                | 默认 / 范围 | 说明 |
| ------- | ----------------- | ------- | -- |
| `masks` | COMFY_AUTOGROW_V3 | —（连线输入） | —  |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| MASK | MASK | 遮罩 |

## 怎么接

- **上游**：LoadImageMask / ImageToMask / SAM3_Detect
- **下游**：VAEEncodeForInpaint / SetLatentNoiseMask / ImageCompositeMasked
- **接线**：上游接 LoadImageMask / ImageToMask / 检测类节点的 MASK，输出去 VAEEncodeForInpaint、SetLatentNoiseMask 或 ImageCompositeMasked；白色为生效区，记得羽化边缘。

## 使用案例

属于「遮罩处理」类节点，向下游提供遮罩数据。从 `masks` 开始填就能跑起来。典型接法：`LoadImageMask` → 本节点 → `VAEEncodeForInpaint`。输出类型是 MASK，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![BatchMasksNode 端口与连线示意](/svg/BatchMasksNode.svg)

## 同类节点

[裁剪遮罩](/nodes/06/CropMask.md) · [羽化遮罩](/nodes/06/FeatherMask.md) · [扩展遮罩](/nodes/06/GrowMask.md) · [图像颜色到遮罩](/nodes/06/ImageColorToMask.md) · [图像转换为遮罩](/nodes/06/ImageToMask.md) · [反转遮罩](/nodes/06/InvertMask.md) · [合成遮罩](/nodes/06/MaskComposite.md) · [预览遮罩](/nodes/06/MaskPreview.md) · [遮罩转换为图像](/nodes/06/MaskToImage.md) · [纯块遮罩](/nodes/06/SolidMask.md) · [遮罩阈值](/nodes/06/ThresholdMask.md) · [VOIDQuadmaskPreprocess](/nodes/06/VOIDQuadmaskPreprocess.md)

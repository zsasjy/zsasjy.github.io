> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# VOIDQuadmaskPreprocess（VOIDQuadmaskPreprocess）

<div class="node-meta"><code>VOIDQuadmaskPreprocess</code><span>image/mask</span><span>角色：遮罩处理</span></div>

VOIDQuadmaskPreprocess 节点通过将遮罩转换为特殊的四层级“四重遮罩”，为 VOID 修复任务准备遮罩。它接收输入遮罩，可选择性地对主要区域进行膨胀处理，然后将遮罩值量化为四个不同层级，分别代表不同的语义区域（主要物体、重叠区域、受影响区域和背景）。最后，它会对遮罩进行反转和归一化，使输出值落在 \[0, 1] 范围内，其中 1.0 表示要移除的区域，0.0 表示要保留的区域。

## 参数

| 参数             | 类型        | 默认 / 范围 | 说明                                 |
| -------------- | --------- | ------- | ---------------------------------- |
| `mask`         | MASK · 遮罩 | —（连线输入） | 待预处理的输入遮罩。                         |
| `dilate_width` | INT       | 0 \~ 50 | 主要遮罩区域的膨胀半径。值为 0 表示不进行膨胀处理。（默认值：0） |

## 输出

| 输出       | 类型   | 说明 |
| -------- | ---- | -- |
| quadmask | MASK | 遮罩 |

## 怎么接

- **上游**：LoadImageMask / ImageToMask / 分割检测
- **下游**：VAEEncodeForInpaint / SetLatentNoiseMask / ImageCompositeMasked
- **接线**：上游接 LoadImageMask / ImageToMask / 检测类节点的 MASK，输出去 VAEEncodeForInpaint、SetLatentNoiseMask 或 ImageCompositeMasked；白色为生效区，记得羽化边缘。

## 使用案例

属于「遮罩处理」类节点，向下游提供遮罩数据。从 `mask`、`dilate_width`（0） 开始填就能跑起来。典型接法：`LoadImageMask` → 本节点 → `VAEEncodeForInpaint`。注意：遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 端口与连线示意

![VOIDQuadmaskPreprocess 端口与连线示意](/svg/VOIDQuadmaskPreprocess.svg)

## 实战提示

- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 同类节点

[裁剪遮罩](/nodes/06/CropMask.md) · [羽化遮罩](/nodes/06/FeatherMask.md) · [扩展遮罩](/nodes/06/GrowMask.md) · [图像颜色到遮罩](/nodes/06/ImageColorToMask.md) · [图像转换为遮罩](/nodes/06/ImageToMask.md) · [反转遮罩](/nodes/06/InvertMask.md) · [合成遮罩](/nodes/06/MaskComposite.md) · [预览遮罩](/nodes/06/MaskPreview.md) · [遮罩转换为图像](/nodes/06/MaskToImage.md) · [纯块遮罩](/nodes/06/SolidMask.md) · [遮罩阈值](/nodes/06/ThresholdMask.md) · [批量mask](/nodes/06/BatchMasksNode.md)

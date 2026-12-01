> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 遮罩阈值（ThresholdMask）

<div class="node-meta"><code>ThresholdMask</code><span>image/mask</span><span>角色：遮罩处理</span><span class="star">★ 常用节点</span></div>

ThresholdMask 节点通过应用阈值将掩码转换为二值掩码。它将输入掩码中的每个像素与指定的阈值进行比较，并创建一个新掩码，其中高于阈值的像素变为 1（白色），低于或等于阈值的像素变为 0（黑色）。

## 参数

| 参数      | 类型        | 默认 / 范围            | 说明        |
| ------- | --------- | ------------------ | --------- |
| `mask`  | MASK · 遮罩 | —（连线输入）            | 白色区域参与运算。 |
| `value` | FLOAT     | 0.0 \~ 1.0，步长 0.01 | 常量值输出。    |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| MASK | MASK | 遮罩 |

## 怎么接

- **上游**：LoadImageMask / ImageToMask / 分割检测
- **下游**：VAEEncodeForInpaint / SetLatentNoiseMask / ImageCompositeMasked
- **接线**：上游接 LoadImageMask / ImageToMask / 检测类节点的 MASK，输出去 VAEEncodeForInpaint、SetLatentNoiseMask 或 ImageCompositeMasked；白色为生效区，记得羽化边缘。

## 使用案例

属于「遮罩处理」类节点，向下游提供遮罩数据。从 `mask`、`value`（0.5） 开始填就能跑起来。典型接法：`LoadImageMask` → 本节点 → `VAEEncodeForInpaint`。注意：遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 端口与连线示意

![ThresholdMask 端口与连线示意](/svg/ThresholdMask.svg)

## 实战提示

- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 同类节点

[裁剪遮罩](/nodes/06/CropMask.md) · [羽化遮罩](/nodes/06/FeatherMask.md) · [扩展遮罩](/nodes/06/GrowMask.md) · [图像颜色到遮罩](/nodes/06/ImageColorToMask.md) · [图像转换为遮罩](/nodes/06/ImageToMask.md) · [反转遮罩](/nodes/06/InvertMask.md) · [合成遮罩](/nodes/06/MaskComposite.md) · [预览遮罩](/nodes/06/MaskPreview.md) · [遮罩转换为图像](/nodes/06/MaskToImage.md) · [纯块遮罩](/nodes/06/SolidMask.md) · [批量mask](/nodes/06/BatchMasksNode.md) · [VOIDQuadmaskPreprocess](/nodes/06/VOIDQuadmaskPreprocess.md)

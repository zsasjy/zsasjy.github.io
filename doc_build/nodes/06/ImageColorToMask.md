> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像颜色到遮罩（ImageColorToMask）

<div class="node-meta"><code>ImageColorToMask</code><span>image/mask</span><span>角色：遮罩处理</span><span class="star">★ 常用节点</span></div>

`ImageColorToMask` 节点旨在将图像中的指定颜色转换为遮罩。它处理一张图像和一个目标颜色，生成一个突出显示该指定颜色的遮罩，便于执行基于颜色的分割或对象隔离等操作。

## 参数

| 参数      | 类型         | 默认 / 范围       | 说明                     |
| ------- | ---------- | ------------- | ---------------------- |
| `image` | IMAGE · 图像 | —（连线输入）       | RGB 图像输入；尺寸不一致会被缩放或裁切。 |
| `color` | INT        | 0 \~ 16777215 | 支持十六进制或预设色名。           |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| MASK | MASK | 遮罩 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncodeForInpaint / SetLatentNoiseMask / ImageCompositeMasked
- **接线**：上游接 LoadImageMask / ImageToMask / 检测类节点的 MASK，输出去 VAEEncodeForInpaint、SetLatentNoiseMask 或 ImageCompositeMasked；白色为生效区，记得羽化边缘。

## 使用案例

属于「遮罩处理」类节点，向下游提供遮罩数据。从 `image`、`color`（0） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncodeForInpaint`。输出类型是 MASK，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageColorToMask 端口与连线示意](/svg/ImageColorToMask.svg)

## 同类节点

[裁剪遮罩](/nodes/06/CropMask.md) · [羽化遮罩](/nodes/06/FeatherMask.md) · [扩展遮罩](/nodes/06/GrowMask.md) · [图像转换为遮罩](/nodes/06/ImageToMask.md) · [反转遮罩](/nodes/06/InvertMask.md) · [合成遮罩](/nodes/06/MaskComposite.md) · [预览遮罩](/nodes/06/MaskPreview.md) · [遮罩转换为图像](/nodes/06/MaskToImage.md) · [纯块遮罩](/nodes/06/SolidMask.md) · [遮罩阈值](/nodes/06/ThresholdMask.md) · [批量mask](/nodes/06/BatchMasksNode.md) · [VOIDQuadmaskPreprocess](/nodes/06/VOIDQuadmaskPreprocess.md)

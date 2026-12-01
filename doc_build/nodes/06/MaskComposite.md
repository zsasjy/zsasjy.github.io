> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 合成遮罩（MaskComposite）

<div class="node-meta"><code>MaskComposite</code><span>image/mask</span><span>角色：遮罩处理</span><span class="star">★ 常用节点</span></div>

此节点专门用于通过加法、减法及逻辑运算等多种操作，将两个遮罩输入合并，生成新的修改后遮罩。它抽象地处理遮罩数据的操作，以实现复杂的遮罩效果，是基于遮罩的图像编辑与处理工作流程中的关键组件。

## 参数

| 参数            | 类型        | 默认 / 范围                          | 说明                                     |
| ------------- | --------- | -------------------------------- | -------------------------------------- |
| `destination` | MASK · 遮罩 | —（连线输入）                          | 被粘贴/裁剪的底图。                             |
| `source`      | MASK · 遮罩 | —（连线输入）                          | 提供内容的一方。                               |
| `x`           | INT       | 0 \~ 16384                       | 源遮罩应用于目标遮罩时的水平偏移量，影响复合结果的定位。           |
| `y`           | INT       | 0 \~ 16384                       | 源遮罩应用于目标遮罩时的垂直偏移量，影响复合结果的定位。           |
| `operation`   | COMBO     | multiply、add、subtract、and …共 6 项 | add / subtract / and / or / xor 等布尔运算。 |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| MASK | MASK | 遮罩 |

## 怎么接

- **上游**：LoadImageMask / ImageToMask / 分割检测
- **下游**：VAEEncodeForInpaint / SetLatentNoiseMask / ImageCompositeMasked
- **接线**：上游接 LoadImageMask / ImageToMask / 检测类节点的 MASK，输出去 VAEEncodeForInpaint、SetLatentNoiseMask 或 ImageCompositeMasked；白色为生效区，记得羽化边缘。

## 使用案例

属于「遮罩处理」类节点，向下游提供遮罩数据。从 `destination`、`source`、`x`（0） 开始填就能跑起来。典型接法：`LoadImageMask` → 本节点 → `VAEEncodeForInpaint`。输出类型是 MASK，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![MaskComposite 端口与连线示意](/svg/MaskComposite.svg)

## 同类节点

[裁剪遮罩](/nodes/06/CropMask.md) · [羽化遮罩](/nodes/06/FeatherMask.md) · [扩展遮罩](/nodes/06/GrowMask.md) · [图像颜色到遮罩](/nodes/06/ImageColorToMask.md) · [图像转换为遮罩](/nodes/06/ImageToMask.md) · [反转遮罩](/nodes/06/InvertMask.md) · [预览遮罩](/nodes/06/MaskPreview.md) · [遮罩转换为图像](/nodes/06/MaskToImage.md) · [纯块遮罩](/nodes/06/SolidMask.md) · [遮罩阈值](/nodes/06/ThresholdMask.md) · [批量mask](/nodes/06/BatchMasksNode.md) · [VOIDQuadmaskPreprocess](/nodes/06/VOIDQuadmaskPreprocess.md)

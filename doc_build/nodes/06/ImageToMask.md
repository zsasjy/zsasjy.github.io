> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像转换为遮罩（ImageToMask）

<div class="node-meta"><code>ImageToMask</code><span>image/mask</span><span>角色：遮罩处理</span><span class="star">★ 常用节点</span></div>

ImageToMask 节点旨在根据指定的颜色通道将图像转换为遮罩。它允许提取图像中对应红色、绿色、蓝色或 Alpha 通道的遮罩层，便于执行需要特定通道遮罩或处理的操作。

## 参数

| 参数        | 类型         | 默认 / 范围              | 说明                               |
| --------- | ---------- | -------------------- | -------------------------------- |
| `image`   | IMAGE · 图像 | —（连线输入）              | RGB 图像输入；尺寸不一致会被缩放或裁切。           |
| `channel` | COMBO      | red、green、blue、alpha | red/green/blue/alpha，决定从哪个通道取遮罩。 |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| MASK | MASK | 遮罩 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncodeForInpaint / SetLatentNoiseMask / ImageCompositeMasked
- **接线**：上游接 LoadImageMask / ImageToMask / 检测类节点的 MASK，输出去 VAEEncodeForInpaint、SetLatentNoiseMask 或 ImageCompositeMasked；白色为生效区，记得羽化边缘。

## 使用案例

属于「遮罩处理」类节点，向下游提供遮罩数据。从 `image`、`channel`（red、green、blue、alpha） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncodeForInpaint`。输出类型是 MASK，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageToMask 端口与连线示意](/svg/ImageToMask.svg)

## 同类节点

[裁剪遮罩](/nodes/06/CropMask.md) · [羽化遮罩](/nodes/06/FeatherMask.md) · [扩展遮罩](/nodes/06/GrowMask.md) · [图像颜色到遮罩](/nodes/06/ImageColorToMask.md) · [反转遮罩](/nodes/06/InvertMask.md) · [合成遮罩](/nodes/06/MaskComposite.md) · [预览遮罩](/nodes/06/MaskPreview.md) · [遮罩转换为图像](/nodes/06/MaskToImage.md) · [纯块遮罩](/nodes/06/SolidMask.md) · [遮罩阈值](/nodes/06/ThresholdMask.md) · [批量mask](/nodes/06/BatchMasksNode.md) · [VOIDQuadmaskPreprocess](/nodes/06/VOIDQuadmaskPreprocess.md)

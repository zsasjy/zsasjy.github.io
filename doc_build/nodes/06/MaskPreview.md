> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 预览遮罩（MaskPreview）

<div class="node-meta"><code>MaskPreview</code><span>image/mask</span><span>角色：输出落盘</span><span class="star">★ 常用节点</span></div>

The MaskPreview 节点直接在 ComfyUI 界面中显示遮罩数据的可视化预览，而不会将其保存到输出目录。这让你可以在工作流中的任意位置检查遮罩，同时该遮罩还会原样通过该节点，以便继续在下游使用。

## 参数

| 参数     | 类型        | 默认 / 范围 | 说明                              |
| ------ | --------- | ------- | ------------------------------- |
| `mask` | MASK · 遮罩 | —（连线输入） | 所预览的同一遮罩数据，原样返回，以便可在工作流中的其他位置使用 |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| mask | MASK | 遮罩 |

## 怎么接

- **上游**：LoadImageMask / ImageToMask / 分割检测
- **下游**：VAEEncodeForInpaint / SetLatentNoiseMask / ImageCompositeMasked
- **接线**：把 `mask` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

属于「输出落盘」类节点，向下游提供遮罩数据。从 `mask` 开始填就能跑起来。典型接法：`LoadImageMask` → 本节点 → `VAEEncodeForInpaint`。注意：遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 端口与连线示意

![MaskPreview 端口与连线示意](/svg/MaskPreview.svg)

## 实战提示

- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 同类节点

[裁剪遮罩](/nodes/06/CropMask.md) · [羽化遮罩](/nodes/06/FeatherMask.md) · [扩展遮罩](/nodes/06/GrowMask.md) · [图像颜色到遮罩](/nodes/06/ImageColorToMask.md) · [图像转换为遮罩](/nodes/06/ImageToMask.md) · [反转遮罩](/nodes/06/InvertMask.md) · [合成遮罩](/nodes/06/MaskComposite.md) · [遮罩转换为图像](/nodes/06/MaskToImage.md) · [纯块遮罩](/nodes/06/SolidMask.md) · [遮罩阈值](/nodes/06/ThresholdMask.md) · [批量mask](/nodes/06/BatchMasksNode.md) · [VOIDQuadmaskPreprocess](/nodes/06/VOIDQuadmaskPreprocess.md)

> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载图像（作为遮罩）（LoadImageMask）

<div class="node-meta"><code>LoadImageMask</code><span>image</span><span>角色：遮罩处理</span><span class="star">★ 常用节点</span></div>

LoadImageMask 节点用于从指定路径加载图像及其关联的遮罩，并对其进行处理，以确保与后续图像处理或分析任务的兼容性。该节点专注于处理各种图像格式和条件（例如遮罩的 Alpha 通道是否存在），并通过将图像和遮罩转换为标准化格式，为下游处理做好准备。

## 参数

| 参数        | 类型    | 默认 / 范围              | 说明                               |
| --------- | ----- | -------------------- | -------------------------------- |
| `image`   | COMBO | 文件/选项（运行时列出）         | RGB 图像输入；尺寸不一致会被缩放或裁切。           |
| `channel` | COMBO | alpha、red、green、blue | red/green/blue/alpha，决定从哪个通道取遮罩。 |

## 输出

| 输出 | 类型   | 说明 |
| -- | ---- | -- |
| 遮罩 | MASK | 遮罩 |

## 怎么接

- **上游**：LoadImageMask / ImageToMask / SAM3_Detect
- **下游**：VAEEncodeForInpaint / SetLatentNoiseMask / ImageCompositeMasked
- **接线**：上游接 LoadImageMask / ImageToMask / 检测类节点的 MASK，输出去 VAEEncodeForInpaint、SetLatentNoiseMask 或 ImageCompositeMasked；白色为生效区，记得羽化边缘。

## 使用案例

属于「遮罩处理」类节点，向下游提供遮罩数据。从 `image`（文件/选项（运行时列出））、`channel`（alpha、red、green、blue） 开始填就能跑起来。典型接法：`LoadImageMask` → 本节点 → `VAEEncodeForInpaint`。输出类型是 MASK，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoadImageMask 端口与连线示意](/svg/LoadImageMask.svg)

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md) · [加载图像和文本数据集](/nodes/05/LoadImageTextDataSetFromFolder.md)

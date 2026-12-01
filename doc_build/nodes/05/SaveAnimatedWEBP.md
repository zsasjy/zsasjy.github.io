> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存动画（WEBP）（SaveAnimatedWEBP）

<div class="node-meta"><code>SaveAnimatedWEBP</code><span>image</span><span>角色：输出落盘</span></div>

此节点用于将一系列图像保存为动画 WEBP 文件。它负责将单个帧合并为连贯的动画，应用指定的元数据，并根据质量和压缩设置优化输出。

## 参数

| 参数                | 类型           | 默认 / 范围                 | 说明                                          |
| ----------------- | ------------ | ----------------------- | ------------------------------------------- |
| `images`          | IMAGE · 图像   | —（连线输入）                 | 提供一个 UI 组件，显示保存的动画 WEBP 图像及其元数据，并指示动画是否已启用。 |
| `filename_prefix` | STRING       | 文本                      | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。             |
| `fps`             | FLOAT        | 0.01 \~ 1000.0，步长 0.01  | 每秒帧数，决定视频播放速度与时长。                           |
| `lossless`        | BOOLEAN · 布尔 | true / false            | —                                           |
| `quality`         | INT          | 0 \~ 100                | 0-100 或预设档位，越高体积越大。                         |
| `method`          | COMBO        | default、fastest、slowest | —                                           |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

属于「输出落盘」类节点，向下游提供图像数据。从 `images`、`filename_prefix`（ComfyUI）、`fps`（6.0） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![SaveAnimatedWEBP 端口与连线示意](/svg/SaveAnimatedWEBP.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md)

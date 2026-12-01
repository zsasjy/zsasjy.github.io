> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像对比（ImageCompare）

<div class="node-meta"><code>ImageCompare</code><span>image</span><span>角色：输出落盘</span></div>

Image Compare 节点提供一个可视化界面，通过可拖动的滑块并排比较两张图像。它被设计为输出节点，这意味着它不会将数据传递给其他节点，而是直接在用户界面中显示图像以供检查。

## 参数

| 参数             | 类型           | 默认 / 范围 | 说明                 |
| -------------- | ------------ | ------- | ------------------ |
| `compare_view` | IMAGECOMPARE | —（连线输入） | 在 UI 中启用滑块比较视图的控件。 |
| `image_a`（选填）  | IMAGE · 图像   | —（连线输入） | 要比较的第一张图像。         |
| `image_b`（选填）  | IMAGE · 图像   | —（连线输入） | 要比较的第二张图像。         |

## 输出

无输出端口，用于预览或落盘。

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：—（终点）
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

「图像对比」是链路末端节点，本身不再向下游输出。从 `compare_view` 开始填就能跑起来。典型上游是 `VAEDecode`。

## 端口与连线示意

![ImageCompare 端口与连线示意](/svg/ImageCompare.svg)

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md) · [加载图像和文本数据集](/nodes/05/LoadImageTextDataSetFromFolder.md)

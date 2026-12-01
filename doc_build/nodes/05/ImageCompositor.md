> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 创建分层图像（ImageCompositor）

<div class="node-meta"><code>ImageCompositor</code><span>image</span><span>角色：输出落盘</span></div>

此节点将多个图像图层合并为单个合成图像。它接收使用 Add Layer 节点构建的图层堆栈，并可选择应用合成器编辑器中保存的合成设置，根据图层的放置、大小、旋转、不透明度和混合模式来混合图层。与当前输入匹配的已保存合成将优先使用；否则，节点将根据图层属性进行合成，并将已保存状态标记为过期。

## 参数

| 参数           | 类型         | 默认 / 范围 | 说明                                                                                                                                 |
| ------------ | ---------- | ------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| `layers`     | LAYERS     | —（连线输入） | 要合成的图层堆栈；使用 Add Layer 构建。项按 `z_index` 堆叠，项内的批量帧会展开为连续的图层，项的放置、不透明度和混合模式定义初始合成。如果没有显式的文档画布，大小将是已放置图层的最大范围（尽力而为）。与当前输入匹配的已保存合成将优先使用。 |
| `compositor` | COMPOSITOR | —（连线输入） | 由合成器编辑器保存的分层合成。                                                                                                                    |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |
| MASK  | MASK  | 遮罩 |

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：把 `IMAGE` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

属于「输出落盘」类节点，向下游提供图像数据。从 `layers`、`compositor`（\{}） 开始填就能跑起来。典型接法：`VAEDecode` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageCompositor 端口与连线示意](/svg/ImageCompositor.svg)

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md) · [加载图像和文本数据集](/nodes/05/LoadImageTextDataSetFromFolder.md)

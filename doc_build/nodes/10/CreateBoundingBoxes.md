> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 创建边界框（CreateBoundingBoxes）

<div class="node-meta"><code>CreateBoundingBoxes</code><span>utilities</span><span>角色：输出落盘</span></div>

此节点提供一个画布界面，用于在图像中的物体或文本区域周围绘制边界框。它输出像素空间中的边界框坐标、与 Ideogram 提示格式兼容的结构化元素数据，以及显示带有标签和调色板的绘制框的预览图像。

## 参数

| 参数                  | 类型                        | 默认 / 范围           | 说明                                                      |
| ------------------- | ------------------------- | ----------------- | ------------------------------------------------------- |
| `width`             | INT                       | 64 \~ 16384，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。            |
| `height`            | INT                       | 64 \~ 16384，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                    |
| `editor_state`      | BOUNDING_BOXES            | —（连线输入）           | —                                                       |
| `background`（选填）    | IMAGE · 图像                | —（连线输入）           | —                                                       |
| `bboxes`（选填）        | BOUNDING_BOX,ARRAY,STRING | —（连线输入）           | 像素坐标下的边界框列表，每个框包含 x、y、宽度和高度值。                           |
| `last_incoming`（选填） | BOUNDING_BOXES            | —（连线输入）           | 由画布管理的内部状态：最后初始化画布的上游bboxes值。留空以在下次执行时从bboxes输入重新初始化画布。 |

## 输出

| 输出       | 类型           | 说明    |
| -------- | ------------ | ----- |
| preview  | IMAGE        | 图像    |
| bboxes   | BOUNDING_BOX | 包围盒   |
| elements | ARRAY        | ARRAY |

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：把 `preview` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

属于「输出落盘」类节点，向下游提供图像数据。从 `width`（1024）、`height`（1024）、`editor_state`（\[]） 开始填就能跑起来。典型接法：`VAEDecode` → 本节点 → `VAEEncode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![CreateBoundingBoxes 端口与连线示意](/svg/CreateBoundingBoxes.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[颜色转RGB整数](/nodes/10/ColorToRGBInt.md) · [数学表达式](/nodes/10/ComfyMathExpression.md) · [数字转换](/nodes/10/ComfyNumberConvert.md) · [创建列表](/nodes/10/CreateList.md) · [曲线编辑器](/nodes/10/CurveEditor.md) · [自定义组合](/nodes/10/CustomCombo.md) · [GetItemFromList](/nodes/10/GetItemFromList.md) · [图像直方图](/nodes/10/ImageHistogram.md) · [预览任意](/nodes/10/PreviewAny.md) · [分辨率选择器](/nodes/10/ResolutionSelector.md) · [种子](/nodes/10/SeedNode.md)

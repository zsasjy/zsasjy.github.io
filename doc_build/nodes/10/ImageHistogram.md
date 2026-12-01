> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像直方图（ImageHistogram）

<div class="node-meta"><code>ImageHistogram</code><span>utilities</span><span>角色：功能节点</span></div>

ImageHistogram 节点分析输入图像的颜色分布。它计算并输出多个直方图，这些图形显示了图像中具有每种可能强度值的像素数量。它为红色、绿色和蓝色通道生成单独的直方图，一个复合 RGB 直方图，以及一个基于标准亮度公式的亮度直方图。每个直方图包含 256 个区间，覆盖从 0 到 255 的强度级别。

## 参数

| 参数      | 类型         | 默认 / 范围 | 说明                     |
| ------- | ---------- | ------- | ---------------------- |
| `image` | IMAGE · 图像 | —（连线输入） | RGB 图像输入；尺寸不一致会被缩放或裁切。 |

## 输出

| 输出        | 类型        | 说明        |
| --------- | --------- | --------- |
| rgb       | HISTOGRAM | HISTOGRAM |
| luminance | HISTOGRAM | HISTOGRAM |
| red       | HISTOGRAM | HISTOGRAM |
| green     | HISTOGRAM | HISTOGRAM |
| blue      | HISTOGRAM | HISTOGRAM |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：同类型下游
- **接线**：上游由 LoadImage / VAEDecode 提供 `image`，输出 `rgb`（HISTOGRAM） 交给 同类型下游。

## 使用案例

从 `image` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `同类型下游`。输出类型是 HISTOGRAM，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageHistogram 端口与连线示意](/svg/ImageHistogram.svg)

## 同类节点

[颜色转RGB整数](/nodes/10/ColorToRGBInt.md) · [数学表达式](/nodes/10/ComfyMathExpression.md) · [数字转换](/nodes/10/ComfyNumberConvert.md) · [创建边界框](/nodes/10/CreateBoundingBoxes.md) · [创建列表](/nodes/10/CreateList.md) · [曲线编辑器](/nodes/10/CurveEditor.md) · [自定义组合](/nodes/10/CustomCombo.md) · [GetItemFromList](/nodes/10/GetItemFromList.md) · [预览任意](/nodes/10/PreviewAny.md) · [分辨率选择器](/nodes/10/ResolutionSelector.md) · [种子](/nodes/10/SeedNode.md)

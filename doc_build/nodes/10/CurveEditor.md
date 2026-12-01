> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 曲线编辑器（CurveEditor）

<div class="node-meta"><code>CurveEditor</code><span>utilities</span><span>角色：功能节点</span></div>

Curve Editor 节点提供了一个可视化界面，用于调整和微调曲线。您可以在节点界面中直接修改输入曲线的形状，并可选择在旁边显示直方图作为视觉参考。该节点支持编辑过程中的中间输出，让您在修改时实时查看结果，并输出修改后的曲线，供工作流中的其他部分使用。

## 参数

| 参数              | 类型        | 默认 / 范围 | 说明 |
| --------------- | --------- | ------- | -- |
| `curve`         | CURVE     | —（连线输入） | —  |
| `histogram`（选填） | HISTOGRAM | —（连线输入） | —  |

## 输出

| 输出    | 类型    | 说明    |
| ----- | ----- | ----- |
| curve | CURVE | CURVE |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：上游由 同类型上游 提供 `curve`，输出 `curve`（CURVE） 交给 同类型下游。

## 使用案例

从 `curve`（\{'points': \[\['0.0', '0.0'], \['1.0', '1.0']], 'interpolation': 'monotone_cubic'}） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 CURVE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CurveEditor 端口与连线示意](/svg/CurveEditor.svg)

## 同类节点

[颜色转RGB整数](/nodes/10/ColorToRGBInt.md) · [数学表达式](/nodes/10/ComfyMathExpression.md) · [数字转换](/nodes/10/ComfyNumberConvert.md) · [创建边界框](/nodes/10/CreateBoundingBoxes.md) · [创建列表](/nodes/10/CreateList.md) · [自定义组合](/nodes/10/CustomCombo.md) · [GetItemFromList](/nodes/10/GetItemFromList.md) · [图像直方图](/nodes/10/ImageHistogram.md) · [预览任意](/nodes/10/PreviewAny.md) · [分辨率选择器](/nodes/10/ResolutionSelector.md) · [种子](/nodes/10/SeedNode.md)

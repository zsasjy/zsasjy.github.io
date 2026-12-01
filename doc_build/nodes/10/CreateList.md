> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 创建列表（CreateList）

<div class="node-meta"><code>CreateList</code><span>utilities</span><span>角色：功能节点</span></div>

Create List 节点将多个输入合并为一个按顺序排列的列表。它接受任意数量的输入槽，这些输入槽共享相同的数据类型，并按槽位连接顺序将其中的项拼接起来。结果是一个包含所有已连接项的列表。

## 参数

| 参数       | 类型                | 默认 / 范围 | 说明 |
| -------- | ----------------- | ------- | -- |
| `inputs` | COMFY_AUTOGROW_V3 | —（连线输入） | —  |

## 输出

| 输出   | 类型 | 说明 |
| ---- | -- | -- |
| list | \* | \* |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：上游由 同类型上游 提供 `inputs`，输出 `list`（\*） 交给 同类型下游。

## 使用案例

从 `inputs` 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 \*，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CreateList 端口与连线示意](/svg/CreateList.svg)

## 同类节点

[颜色转RGB整数](/nodes/10/ColorToRGBInt.md) · [数学表达式](/nodes/10/ComfyMathExpression.md) · [数字转换](/nodes/10/ComfyNumberConvert.md) · [创建边界框](/nodes/10/CreateBoundingBoxes.md) · [曲线编辑器](/nodes/10/CurveEditor.md) · [自定义组合](/nodes/10/CustomCombo.md) · [GetItemFromList](/nodes/10/GetItemFromList.md) · [图像直方图](/nodes/10/ImageHistogram.md) · [预览任意](/nodes/10/PreviewAny.md) · [分辨率选择器](/nodes/10/ResolutionSelector.md) · [种子](/nodes/10/SeedNode.md)

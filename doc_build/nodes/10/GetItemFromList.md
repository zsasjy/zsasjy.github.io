> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# GetItemFromList（GetItemFromList）

<div class="node-meta"><code>GetItemFromList</code><span>utilities</span><span>角色：功能节点</span></div>

此节点从列表中返回单个项，并根据其位置进行选择。你提供列表以及所需项的索引编号，节点会输出该项。这使其适用于从一组值中挑选一个特定元素，例如从一批图像中挑选某一张图像。

## 参数

| 参数      | 类型  | 默认 / 范围 | 说明                                                   |
| ------- | --- | ------- | ---------------------------------------------------- |
| `list`  | \*  | —（连线输入） | 要从中选择值的列表。由于此节点被标记为接受列表输入，连接的值会作为一组项目处理。             |
| `index` | INT | 整数      | 要返回项的位置。该值从 0 开始，因此 `0` 返回第一项，`1` 返回第二项，依此类推（默认值：0）。 |

## 输出

| 输出 | 类型 | 说明 |
| -- | -- | -- |
| \* | \* | \* |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：上游由 同类型上游 提供 `list`，输出 `*` 交给 同类型下游。

## 使用案例

从 `list`、`index`（0） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 \*，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![GetItemFromList 端口与连线示意](/svg/GetItemFromList.svg)

## 同类节点

[颜色转RGB整数](/nodes/10/ColorToRGBInt.md) · [数学表达式](/nodes/10/ComfyMathExpression.md) · [数字转换](/nodes/10/ComfyNumberConvert.md) · [创建边界框](/nodes/10/CreateBoundingBoxes.md) · [创建列表](/nodes/10/CreateList.md) · [曲线编辑器](/nodes/10/CurveEditor.md) · [自定义组合](/nodes/10/CustomCombo.md) · [图像直方图](/nodes/10/ImageHistogram.md) · [预览任意](/nodes/10/PreviewAny.md) · [分辨率选择器](/nodes/10/ResolutionSelector.md) · [种子](/nodes/10/SeedNode.md)

> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 自定义组合（CustomCombo）

<div class="node-meta"><code>CustomCombo</code><span>utilities</span><span>角色：文本工具</span></div>

Custom Combo 节点允许你为下拉菜单定义自己的文本选项列表，而不是从固定值中选择。它是以前端为重点的节点，同时也具有后端表示，因此包含它的工作流可保持兼容。当你选择一个选项时，该节点会输出所选文本及其索引位置。

## 参数

| 参数       | 类型    | 默认 / 范围      | 说明 |
| -------- | ----- | ------------ | -- |
| `choice` | COMBO | 文件/选项（运行时列出） | —  |

## 输出

| 输出     | 类型     | 说明 |
| ------ | ------ | -- |
| STRING | STRING | 文本 |
| INDEX  | INT    | 整数 |

## 怎么接

- **上游**：PrimitiveString / 上一级文本节点
- **下游**：CLIPTextEncode.text / SaveText / 其他文本节点
- **接线**：纯文本处理：上游接 PrimitiveString 或上一级文本节点，输出接 CLIPTextEncode 的 `text`、SaveText 或文件名参数，用来批量生成/改写提示词。

## 使用案例

从 `choice`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`PrimitiveString` → 本节点 → `CLIPTextEncode.text`。输出类型是 STRING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CustomCombo 端口与连线示意](/svg/CustomCombo.svg)

## 同类节点

[颜色转RGB整数](/nodes/10/ColorToRGBInt.md) · [数学表达式](/nodes/10/ComfyMathExpression.md) · [数字转换](/nodes/10/ComfyNumberConvert.md) · [创建边界框](/nodes/10/CreateBoundingBoxes.md) · [创建列表](/nodes/10/CreateList.md) · [曲线编辑器](/nodes/10/CurveEditor.md) · [GetItemFromList](/nodes/10/GetItemFromList.md) · [图像直方图](/nodes/10/ImageHistogram.md) · [预览任意](/nodes/10/PreviewAny.md) · [分辨率选择器](/nodes/10/ResolutionSelector.md) · [种子](/nodes/10/SeedNode.md)

> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 种子（SeedNode）

<div class="node-meta"><code>SeedNode</code><span>utilities</span><span>角色：数值读取</span></div>

Seed 节点提供一个整数值，可用作种子来控制其他节点中随机操作的可复现性。通过提供一致的起始值，它有助于在需要时保持生成结果可重复。

## 参数

| 参数     | 类型  | 默认 / 范围 | 说明      |
| ------ | --- | ------- | ------- |
| `seed` | INT | ≥ 0     | 生成的种子值。 |

## 输出

| 输出   | 类型  | 说明 |
| ---- | --- | -- |
| seed | INT | 整数 |

## 怎么接

- **上游**：图像/潜空间/视频数据
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `seed`（≥ 0） 开始填就能跑起来。典型接法：`图像` → 本节点 → `任何 INT 参数口`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![SeedNode 端口与连线示意](/svg/SeedNode.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 同类节点

[颜色转RGB整数](/nodes/10/ColorToRGBInt.md) · [数学表达式](/nodes/10/ComfyMathExpression.md) · [数字转换](/nodes/10/ComfyNumberConvert.md) · [创建边界框](/nodes/10/CreateBoundingBoxes.md) · [创建列表](/nodes/10/CreateList.md) · [曲线编辑器](/nodes/10/CurveEditor.md) · [自定义组合](/nodes/10/CustomCombo.md) · [GetItemFromList](/nodes/10/GetItemFromList.md) · [图像直方图](/nodes/10/ImageHistogram.md) · [预览任意](/nodes/10/PreviewAny.md) · [分辨率选择器](/nodes/10/ResolutionSelector.md)

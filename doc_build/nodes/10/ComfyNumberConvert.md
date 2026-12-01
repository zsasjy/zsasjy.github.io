> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 数字转换（ComfyNumberConvert）

<div class="node-meta"><code>ComfyNumberConvert</code><span>utilities</span><span>角色：数值读取</span></div>

Number Convert 节点可将各种输入数据类型转换为数值。它接受一个类型为整数、浮点数、字符串或布尔值的单一输入，并生成两个输出：一个浮点数和一个整数。这适用于将文本或逻辑值转换为工作流中其他数学或处理节点可使用的格式。

## 参数

| 参数      | 类型                       | 默认 / 范围 | 说明     |
| ------- | ------------------------ | ------- | ------ |
| `value` | INT,FLOAT,STRING,BOOLEAN | —（连线输入） | 常量值输出。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| FLOAT | FLOAT | 浮点 |
| INT   | INT   | 整数 |

## 怎么接

- **上游**：图像/潜空间/视频数据
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `value` 开始填就能跑起来。典型接法：`图像` → 本节点 → `任何 INT 参数口`。输出类型是 FLOAT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ComfyNumberConvert 端口与连线示意](/svg/ComfyNumberConvert.svg)

## 同类节点

[颜色转RGB整数](/nodes/10/ColorToRGBInt.md) · [数学表达式](/nodes/10/ComfyMathExpression.md) · [创建边界框](/nodes/10/CreateBoundingBoxes.md) · [创建列表](/nodes/10/CreateList.md) · [曲线编辑器](/nodes/10/CurveEditor.md) · [自定义组合](/nodes/10/CustomCombo.md) · [GetItemFromList](/nodes/10/GetItemFromList.md) · [图像直方图](/nodes/10/ImageHistogram.md) · [预览任意](/nodes/10/PreviewAny.md) · [分辨率选择器](/nodes/10/ResolutionSelector.md) · [种子](/nodes/10/SeedNode.md)

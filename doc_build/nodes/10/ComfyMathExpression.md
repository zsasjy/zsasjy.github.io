> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 数学表达式（ComfyMathExpression）

<div class="node-meta"><code>ComfyMathExpression</code><span>utilities</span><span>角色：数值读取</span></div>

ComfyMathExpression 节点会计算你以文本形式编写的数学公式。该公式可以使用 `a`、`b`、`c` 等字母名称来引用节点的输入值，并且你可以通过可增长的 `values` 组添加任意数量的输入值。计算结果会同时以浮点数、整数和布尔值的形式返回。

## 参数

| 参数           | 类型                | 默认 / 范围 | 说明 |
| ------------ | ----------------- | ------- | -- |
| `expression` | STRING            | 多行文本    | —  |
| `values`     | COMFY_AUTOGROW_V3 | —（连线输入） | —  |

## 输出

| 输出    | 类型      | 说明 |
| ----- | ------- | -- |
| FLOAT | FLOAT   | 浮点 |
| INT   | INT     | 整数 |
| BOOL  | BOOLEAN | 布尔 |

## 怎么接

- **上游**：图像/潜空间/视频数据
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `expression`（a + b）、`values` 开始填就能跑起来。典型接法：`图像` → 本节点 → `任何 INT 参数口`。输出类型是 FLOAT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ComfyMathExpression 端口与连线示意](/svg/ComfyMathExpression.svg)

## 同类节点

[颜色转RGB整数](/nodes/10/ColorToRGBInt.md) · [数字转换](/nodes/10/ComfyNumberConvert.md) · [创建边界框](/nodes/10/CreateBoundingBoxes.md) · [创建列表](/nodes/10/CreateList.md) · [曲线编辑器](/nodes/10/CurveEditor.md) · [自定义组合](/nodes/10/CustomCombo.md) · [GetItemFromList](/nodes/10/GetItemFromList.md) · [图像直方图](/nodes/10/ImageHistogram.md) · [预览任意](/nodes/10/PreviewAny.md) · [分辨率选择器](/nodes/10/ResolutionSelector.md) · [种子](/nodes/10/SeedNode.md)

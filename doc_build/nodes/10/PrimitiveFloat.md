> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 浮点数（PrimitiveFloat）

<div class="node-meta"><code>PrimitiveFloat</code><span>utilities/primitive</span><span>角色：数值读取</span></div>

PrimitiveFloat 节点创建一个可在工作流中使用的浮点数值。它接受单个数字输入并输出该值，从而允许您在 ComfyUI 工作流中定义浮点值并在不同节点之间传递这些值。

## 参数

| 参数      | 类型    | 默认 / 范围                                            | 说明     |
| ------- | ----- | -------------------------------------------------- | ------ |
| `value` | FLOAT | -9223372036854775807 \~ 9223372036854775807，步长 0.1 | 常量值输出。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| FLOAT | FLOAT | 浮点 |

## 怎么接

- **上游**：图像/潜空间/视频数据
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `value`（-9223372036854775807 \~ 9223372036854775807，步长 0.1） 开始填就能跑起来。典型接法：`图像` → 本节点 → `任何 INT 参数口`。输出类型是 FLOAT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![PrimitiveFloat 端口与连线示意](/svg/PrimitiveFloat.svg)

## 同类节点

[布尔值](/nodes/10/PrimitiveBoolean.md) · [边界框](/nodes/10/PrimitiveBoundingBox.md) · [整数](/nodes/10/PrimitiveInt.md) · [字符串](/nodes/10/PrimitiveString.md) · [字符串（多行）](/nodes/10/PrimitiveStringMultiline.md)

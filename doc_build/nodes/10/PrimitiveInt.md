> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 整数（PrimitiveInt）

<div class="node-meta"><code>PrimitiveInt</code><span>utilities/primitive</span><span>角色：数值读取</span></div>

PrimitiveInt 节点提供了一种在工作流中处理整数值的简单方法。它接收一个整数输入并输出相同的值，便于在节点之间传递整数参数，或为其他操作设置特定的数值。

## 参数

| 参数      | 类型  | 默认 / 范围                | 说明     |
| ------- | --- | ---------------------- | ------ |
| `value` | INT | ≥ -9223372036854775807 | 常量值输出。 |

## 输出

| 输出  | 类型  | 说明 |
| --- | --- | -- |
| INT | INT | 整数 |

## 怎么接

- **上游**：图像/潜空间/视频数据
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `value`（≥ -9223372036854775807） 开始填就能跑起来。典型接法：`图像` → 本节点 → `任何 INT 参数口`。输出类型是 INT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![PrimitiveInt 端口与连线示意](/svg/PrimitiveInt.svg)

## 同类节点

[布尔值](/nodes/10/PrimitiveBoolean.md) · [边界框](/nodes/10/PrimitiveBoundingBox.md) · [浮点数](/nodes/10/PrimitiveFloat.md) · [字符串](/nodes/10/PrimitiveString.md) · [字符串（多行）](/nodes/10/PrimitiveStringMultiline.md)

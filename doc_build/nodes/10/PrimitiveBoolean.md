> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 布尔值（PrimitiveBoolean）

<div class="node-meta"><code>PrimitiveBoolean</code><span>utilities/primitive</span><span>角色：逻辑</span></div>

Boolean 节点会将一个布尔值（true/false）传递通过你的工作流。它接收一个布尔输入，并原样返回同一个值，因此你可以将 true/false 设置传递给其他需要该设置值的节点。

## 参数

| 参数      | 类型           | 默认 / 范围      | 说明     |
| ------- | ------------ | ------------ | ------ |
| `value` | BOOLEAN · 布尔 | true / false | 常量值输出。 |

## 输出

| 输出      | 类型      | 说明 |
| ------- | ------- | -- |
| BOOLEAN | BOOLEAN | 布尔 |

## 怎么接

- **上游**：ComfySwitchNode / 比较结果
- **下游**：ComfyAndNode / 开关类节点的布尔口
- **接线**：输出布尔值，接到开关类节点或 ComfySwitchNode 的条件口，用来做分支与开关。

## 使用案例

从 `value`（true / false） 开始填就能跑起来。典型接法：`ComfySwitchNode` → 本节点 → `ComfyAndNode`。输出类型是 BOOLEAN，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![PrimitiveBoolean 端口与连线示意](/svg/PrimitiveBoolean.svg)

## 同类节点

[边界框](/nodes/10/PrimitiveBoundingBox.md) · [浮点数](/nodes/10/PrimitiveFloat.md) · [整数](/nodes/10/PrimitiveInt.md) · [字符串](/nodes/10/PrimitiveString.md) · [字符串（多行）](/nodes/10/PrimitiveStringMultiline.md)

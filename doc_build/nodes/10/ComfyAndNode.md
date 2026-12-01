> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 与（ComfyAndNode）

<div class="node-meta"><code>ComfyAndNode</code><span>utilities/logic</span><span>角色：逻辑</span></div>

And 节点对一组输入值执行逻辑 AND 运算。仅当每个已连接的值都按照 Python 的真值判断规则被视为真值时，它才返回 `true`，因此可用于同时检查多个条件是否全部满足。

## 参数

| 参数       | 类型                | 默认 / 范围 | 说明 |
| -------- | ----------------- | ------- | -- |
| `values` | COMFY_AUTOGROW_V3 | —（连线输入） | —  |

## 输出

| 输出      | 类型      | 说明 |
| ------- | ------- | -- |
| BOOLEAN | BOOLEAN | 布尔 |

## 怎么接

- **上游**：ComfySwitchNode / 比较结果
- **下游**：ComfyAndNode / 开关类节点的布尔口
- **接线**：输出布尔值，接到开关类节点或 ComfySwitchNode 的条件口，用来做分支与开关。

## 使用案例

从 `values` 开始填就能跑起来。典型接法：`ComfySwitchNode` → 本节点 → `ComfyAndNode`。输出类型是 BOOLEAN，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ComfyAndNode 端口与连线示意](/svg/ComfyAndNode.svg)

## 同类节点

[非](/nodes/10/ComfyNotNode.md) · [或](/nodes/10/ComfyOrNode.md) · [切换](/nodes/10/ComfySwitchNode.md)

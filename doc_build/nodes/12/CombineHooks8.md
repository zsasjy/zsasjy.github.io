> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 组合钩子（8 路）（CombineHooks8）

<div class="node-meta"><code>CombineHooks8</code><span>advanced/hooks/combine</span><span>角色：钩子</span></div>

把 8 个钩子按顺序合并成一个钩子组，作用到同一个模型上。

## 参数

| 参数            | 类型         | 默认 / 范围 | 说明 |
| ------------- | ---------- | ------- | -- |
| `hooks_A`（选填） | HOOKS · 钩子 | —（连线输入） | —  |
| `hooks_B`（选填） | HOOKS · 钩子 | —（连线输入） | —  |
| `hooks_C`（选填） | HOOKS · 钩子 | —（连线输入） | —  |
| `hooks_D`（选填） | HOOKS · 钩子 | —（连线输入） | —  |
| `hooks_E`（选填） | HOOKS · 钩子 | —（连线输入） | —  |
| `hooks_F`（选填） | HOOKS · 钩子 | —（连线输入） | —  |
| `hooks_G`（选填） | HOOKS · 钩子 | —（连线输入） | —  |
| `hooks_H`（选填） | HOOKS · 钩子 | —（连线输入） | —  |

## 输出

| 输出 | 类型    | 说明 |
| -- | ----- | -- |
| 钩子 | HOOKS | 钩子 |

## 怎么接

- **上游**：MODEL / CLIP / LORA
- **下游**：SetClipHooks / CombineHooks2 / 模型钩入口
- **接线**：输出 HOOKS 挂到模型的钩子入口（如 SetClipHooks、模型输入的 hooks 口），可再用 CombineHooks 合并多组。

## 使用案例

从 `hooks_A`、`hooks_B`、`hooks_C` 开始填就能跑起来。典型接法：`MODEL` → 本节点 → `SetClipHooks`。输出类型是 HOOKS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CombineHooks8 端口与连线示意](/svg/CombineHooks8.svg)

## 同类节点

[组合钩子（2 路）](/nodes/12/CombineHooks2.md) · [组合钩子（4 路）](/nodes/12/CombineHooks4.md)

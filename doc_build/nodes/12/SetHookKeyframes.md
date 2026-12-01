> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 设置约束关键帧（SetHookKeyframes）

<div class="node-meta"><code>SetHookKeyframes</code><span>advanced/hooks/scheduling</span><span>角色：钩子</span></div>

设置钩子关键帧节点允许您对现有钩子组应用关键帧调度。它接收一个钩子组，并可选择应用关键帧时间信息，以控制生成过程中不同钩子的执行时机。当提供关键帧时，该节点会克隆钩子组，并为组内的所有钩子设置关键帧时间。

## 参数

| 参数            | 类型             | 默认 / 范围 | 说明 |
| ------------- | -------------- | ------- | -- |
| `hooks`       | HOOKS · 钩子     | —（连线输入） | —  |
| `hook_kf`（选填） | HOOK_KEYFRAMES | —（连线输入） | —  |

## 输出

| 输出 | 类型    | 说明 |
| -- | ----- | -- |
| 钩子 | HOOKS | 钩子 |

## 怎么接

- **上游**：MODEL / CLIP / LORA
- **下游**：SetClipHooks / CombineHooks2 / 模型钩入口
- **接线**：输出 HOOKS 挂到模型的钩子入口（如 SetClipHooks、模型输入的 hooks 口），可再用 CombineHooks 合并多组。

## 使用案例

从 `hooks` 开始填就能跑起来。典型接法：`MODEL` → 本节点 → `SetClipHooks`。输出类型是 HOOKS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SetHookKeyframes 端口与连线示意](/svg/SetHookKeyframes.svg)

## 同类节点

[创建约束关键帧](/nodes/12/CreateHookKeyframe.md) · [从浮点数创建约束关键帧](/nodes/12/CreateHookKeyframesFromFloats.md) · [创建约束关键帧插值](/nodes/12/CreateHookKeyframesInterpolated.md)

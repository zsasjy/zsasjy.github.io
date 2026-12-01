> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 创建约束关键帧（CreateHookKeyframe）

<div class="node-meta"><code>CreateHookKeyframe</code><span>advanced/hooks/scheduling</span><span>角色：钩子关键帧</span></div>

创建钩子关键帧节点允许您在生成过程中定义钩子行为发生变化的特定点。它会创建关键帧，在生成进度的特定百分比处修改钩子的强度，并且这些关键帧可以串联在一起，形成复杂的调度模式。

## 参数

| 参数                 | 类型             | 默认 / 范围               | 说明                          |
| ------------------ | -------------- | --------------------- | --------------------------- |
| `strength_mult`    | FLOAT          | -20.0 \~ 20.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。 |
| `start_percent`    | FLOAT          | 0.0 \~ 1.0，步长 0.001   | 从采样进度的该比例开始生效，0 为起点。        |
| `prev_hook_kf`（选填） | HOOK_KEYFRAMES | —（连线输入）               | —                           |

## 输出

| 输出      | 类型             | 说明             |
| ------- | -------------- | -------------- |
| HOOK_KF | HOOK_KEYFRAMES | HOOK_KEYFRAMES |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SetHookKeyframes
- **接线**：输出关键帧曲线，接 SetHookKeyframes，用来让某个钩子的强度随采样进度变化。

## 使用案例

从 `strength_mult`（1.0）、`start_percent`（0.0） 开始填就能跑起来。输出通常接 `SetHookKeyframes`。输出类型是 HOOK_KEYFRAMES，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CreateHookKeyframe 端口与连线示意](/svg/CreateHookKeyframe.svg)

## 同类节点

[从浮点数创建约束关键帧](/nodes/12/CreateHookKeyframesFromFloats.md) · [创建约束关键帧插值](/nodes/12/CreateHookKeyframesInterpolated.md) · [设置约束关键帧](/nodes/12/SetHookKeyframes.md)

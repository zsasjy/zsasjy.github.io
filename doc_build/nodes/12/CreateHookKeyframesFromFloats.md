> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 从浮点数创建约束关键帧（CreateHookKeyframesFromFloats）

<div class="node-meta"><code>CreateHookKeyframesFromFloats</code><span>advanced/hooks/scheduling</span><span>角色：钩子关键帧</span></div>

此节点根据浮点强度值列表创建钩子关键帧，并将它们均匀分布在指定的起始和结束百分比之间。它会生成一系列关键帧，其中每个强度值被分配到动画时间轴上的特定百分比位置。该节点可以创建新的关键帧组，也可以添加到现有关键帧组中，并提供一个选项来打印生成的关键帧以用于调试。

## 参数

| 参数                 | 类型             | 默认 / 范围             | 说明                   |
| ------------------ | -------------- | ------------------- | -------------------- |
| `floats_strength`  | FLOATS         | —（连线输入）             | —                    |
| `start_percent`    | FLOAT          | 0.0 \~ 1.0，步长 0.001 | 从采样进度的该比例开始生效，0 为起点。 |
| `end_percent`      | FLOAT          | 0.0 \~ 1.0，步长 0.001 | 到该比例停止生效，1 为终点。      |
| `print_keyframes`  | BOOLEAN · 布尔   | true / false        | —                    |
| `prev_hook_kf`（选填） | HOOK_KEYFRAMES | —（连线输入）             | —                    |

## 输出

| 输出      | 类型             | 说明             |
| ------- | -------------- | -------------- |
| HOOK_KF | HOOK_KEYFRAMES | HOOK_KEYFRAMES |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SetHookKeyframes
- **接线**：输出关键帧曲线，接 SetHookKeyframes，用来让某个钩子的强度随采样进度变化。

## 使用案例

从 `floats_strength`（-1）、`start_percent`（0.0）、`end_percent`（1.0） 开始填就能跑起来。输出通常接 `SetHookKeyframes`。输出类型是 HOOK_KEYFRAMES，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CreateHookKeyframesFromFloats 端口与连线示意](/svg/CreateHookKeyframesFromFloats.svg)

## 同类节点

[创建约束关键帧](/nodes/12/CreateHookKeyframe.md) · [创建约束关键帧插值](/nodes/12/CreateHookKeyframesInterpolated.md) · [设置约束关键帧](/nodes/12/SetHookKeyframes.md)

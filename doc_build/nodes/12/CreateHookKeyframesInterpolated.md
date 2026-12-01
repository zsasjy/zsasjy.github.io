> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 创建约束关键帧插值（CreateHookKeyframesInterpolated）

<div class="node-meta"><code>CreateHookKeyframesInterpolated</code><span>advanced/hooks/scheduling</span><span>角色：钩子关键帧</span></div>

在起始点和结束点之间创建一系列具有插值强度值的钩子关键帧。该节点会生成多个关键帧，使强度参数在生成过程的指定百分比范围内平滑过渡，并使用多种插值方法来控制过渡曲线。

## 参数

| 参数                 | 类型             | 默认 / 范围                             | 说明                          |
| ------------------ | -------------- | ----------------------------------- | --------------------------- |
| `strength_start`   | FLOAT          | 0.0 \~ 10.0，步长 0.001                | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。 |
| `strength_end`     | FLOAT          | 0.0 \~ 10.0，步长 0.001                | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。 |
| `interpolation`    | COMBO          | linear、ease_in、ease_out、ease_in_out | —                           |
| `start_percent`    | FLOAT          | 0.0 \~ 1.0，步长 0.001                 | 从采样进度的该比例开始生效，0 为起点。        |
| `end_percent`      | FLOAT          | 0.0 \~ 1.0，步长 0.001                 | 到该比例停止生效，1 为终点。             |
| `keyframes_count`  | INT            | 2 \~ 100                            | —                           |
| `print_keyframes`  | BOOLEAN · 布尔   | true / false                        | —                           |
| `prev_hook_kf`（选填） | HOOK_KEYFRAMES | —（连线输入）                             | —                           |

## 输出

| 输出      | 类型             | 说明             |
| ------- | -------------- | -------------- |
| HOOK_KF | HOOK_KEYFRAMES | HOOK_KEYFRAMES |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SetHookKeyframes
- **接线**：输出关键帧曲线，接 SetHookKeyframes，用来让某个钩子的强度随采样进度变化。

## 使用案例

从 `strength_start`（1.0）、`strength_end`（1.0）、`interpolation`（linear、ease_in、ease_out、ease_in_out） 开始填就能跑起来。输出通常接 `SetHookKeyframes`。输出类型是 HOOK_KEYFRAMES，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CreateHookKeyframesInterpolated 端口与连线示意](/svg/CreateHookKeyframesInterpolated.svg)

## 同类节点

[创建约束关键帧](/nodes/12/CreateHookKeyframe.md) · [从浮点数创建约束关键帧](/nodes/12/CreateHookKeyframesFromFloats.md) · [设置约束关键帧](/nodes/12/SetHookKeyframes.md)

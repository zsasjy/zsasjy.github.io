> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 条件间隔范围（ConditioningTimestepsRange）

<div class="node-meta"><code>ConditioningTimestepsRange</code><span>advanced/hooks</span><span>角色：功能节点</span></div>

ConditioningTimestepsRange 节点会创建三个不同的时间步长范围，用于控制生成过程中条件效果的生效时机。该节点接收起始和结束百分比值，并将整个时间步长范围（0.0 到 1.0）划分为三个区间：指定百分比之间的主范围、起始百分比之前的范围以及结束百分比之后的范围。

## 参数

| 参数              | 类型    | 默认 / 范围             | 说明                   |
| --------------- | ----- | ------------------- | -------------------- |
| `start_percent` | FLOAT | 0.0 \~ 1.0，步长 0.001 | 从采样进度的该比例开始生效，0 为起点。 |
| `end_percent`   | FLOAT | 0.0 \~ 1.0，步长 0.001 | 到该比例停止生效，1 为终点。      |

## 输出

| 输出              | 类型              | 说明              |
| --------------- | --------------- | --------------- |
| TIMESTEPS_RANGE | TIMESTEPS_RANGE | TIMESTEPS_RANGE |
| BEFORE_RANGE    | TIMESTEPS_RANGE | TIMESTEPS_RANGE |
| AFTER_RANGE     | TIMESTEPS_RANGE | TIMESTEPS_RANGE |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `TIMESTEPS_RANGE` 供下游使用。

## 使用案例

从 `start_percent`（0.0）、`end_percent`（1.0） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 TIMESTEPS_RANGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ConditioningTimestepsRange 端口与连线示意](/svg/ConditioningTimestepsRange.svg)

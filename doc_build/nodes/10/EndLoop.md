> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# EndLoop（EndLoop）

<div class="node-meta"><code>EndLoop</code><span>utilities/looping</span><span>角色：功能节点</span></div>

End Loop 标记循环块的结束。它收集循环体中最后一个节点产生的值，并根据 `accumulate` 设置返回仅最终迭代或每次迭代的值，同时还将一个值传回 Start Loop，以便下一次迭代可以开始。

## 参数

| 参数                         | 类型                 | 默认 / 范围      | 说明                                                                     |
| -------------------------- | ------------------ | ------------ | ---------------------------------------------------------------------- |
| `accumulate`               | BOOLEAN · 布尔       | true / false | 启用时返回每次迭代的 `output_value`；否则仅返回最终迭代。                                   |
| `output_value`（选填）         | COMFY_MATCHTYPE_V3 | —（连线输入）      | 由 End Loop 返回的值。根据 `accumulate`，它返回最终迭代或所有迭代。                          |
| `next_iteration_value`（选填） | COMFY_MATCHTYPE_V3 | —（连线输入）      | 从 End Loop 发送回 Start Loop 的值，用于下一次迭代。                                  |
| `terminations`（选填）         | COMFY_AUTOGROW_V3  | —（连线输入）      | 连接必须在每次迭代时执行的输出。它们的值不会被返回。可增长槽位，命名为 `termination_1`、`termination_2` 等。 |

## 输出

| 输出      | 类型                 | 说明                 |
| ------- | ------------------ | ------------------ |
| outputs | COMFY_MATCHTYPE_V3 | COMFY_MATCHTYPE_V3 |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：上游由 同类型上游 提供 `output_value`，输出 `outputs`（COMFY_MATCHTYPE_V3） 交给 同类型下游。

## 使用案例

从 `accumulate`（False） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 COMFY_MATCHTYPE_V3，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![EndLoop 端口与连线示意](/svg/EndLoop.svg)

## 同类节点

[StartLoop](/nodes/10/StartLoop.md)

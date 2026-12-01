> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 随机噪波（RandomNoise）

<div class="node-meta"><code>RandomNoise</code><span>model/sampling/noise</span><span>角色：噪声源</span><span class="star">★ 常用节点</span></div>

RandomNoise 节点基于种子值创建一个噪声生成器，用于采样过程。相同的种子始终生成相同的噪声模式，从而在多次运行中保持一致且可复现的结果。采样器在处理潜在图像时使用生成的噪声。

## 参数

| 参数           | 类型  | 默认 / 范围 | 说明                        |
| ------------ | --- | ------- | ------------------------- |
| `noise_seed` | INT | ≥ 0     | 为加噪节点指定种子，配合「生成后控制」可批量出图。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| NOISE | NOISE | 噪声 |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SamplerCustomAdvanced / AddNoise
- **接线**：输出 NOISE 给 SamplerCustomAdvanced 的 `noise`；要复现结果就用固定种子的 RandomNoise。

## 使用案例

属于「噪声源」类节点，向下游提供噪声对象。从 `noise_seed`（0） 开始填就能跑起来。输出通常接 `SamplerCustomAdvanced`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![RandomNoise 端口与连线示意](/svg/RandomNoise.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 同类节点

[添加噪波](/nodes/02/AddNoise.md) · [禁用噪波](/nodes/02/DisableNoise.md)

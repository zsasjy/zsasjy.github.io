> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 打乱视频列表（ShuffleVideoDataset）

<div class="node-meta"><code>ShuffleVideoDataset</code><span>video/batch</span><span>角色：视频处理</span></div>

此节点接收一个视频列表并随机重新排序。它使用随机种子使洗牌可复现，因此相同的种子始终产生相同的输出顺序。

## 参数

| 参数       | 类型         | 默认 / 范围 | 说明                                      |
| -------- | ---------- | ------- | --------------------------------------- |
| `videos` | VIDEO · 视频 | —（连线输入） | —                                       |
| `seed`   | INT        | ≥ 0     | 决定初始噪声。同种子 + 同参数可完全复现；换种子换构图。上限 2^64-1。 |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| videos | VIDEO | 视频 |

## 怎么接

- **上游**：LoadVideo / CreateVideo
- **下游**：SaveVideo
- **接线**：输出 VIDEO 交给 SaveVideo；上游通常是 LoadVideo 或视频合成节点。

## 使用案例

属于「视频处理」类节点，向下游提供视频对象。从 `videos`、`seed`（0） 开始填就能跑起来。典型接法：`LoadVideo` → 本节点 → `SaveVideo`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![ShuffleVideoDataset 端口与连线示意](/svg/ShuffleVideoDataset.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 同类节点

[打乱视频-文本对](/nodes/07/ShuffleVideoTextDataset.md)

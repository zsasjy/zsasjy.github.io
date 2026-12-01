> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 打乱视频-文本对（ShuffleVideoTextDataset）

<div class="node-meta"><code>ShuffleVideoTextDataset</code><span>video/batch</span><span>角色：视频处理</span></div>

此节点会随机打乱列表中“视频-文本”对的顺序，确保每个视频仍与其对应的文本配对。它接收两个长度相等的列表，并对两者应用相同的随机排列，从而在打乱后保持原始配对关系。种子（`seed`）值控制打乱顺序，以便结果可复现。

## 参数

| 参数       | 类型         | 默认 / 范围 | 说明                                      |
| -------- | ---------- | ------- | --------------------------------------- |
| `videos` | VIDEO · 视频 | —（连线输入） | —                                       |
| `texts`  | STRING     | 文本      | —                                       |
| `seed`   | INT        | ≥ 0     | 决定初始噪声。同种子 + 同参数可完全复现；换种子换构图。上限 2^64-1。 |

## 输出

| 输出     | 类型     | 说明 |
| ------ | ------ | -- |
| videos | VIDEO  | 视频 |
| texts  | STRING | 文本 |

## 怎么接

- **上游**：LoadVideo / CreateVideo
- **下游**：SaveVideo
- **接线**：输出 VIDEO 交给 SaveVideo；上游通常是 LoadVideo 或视频合成节点。

## 使用案例

属于「视频处理」类节点，向下游提供视频对象。从 `videos`、`texts`（文本）、`seed`（0） 开始填就能跑起来。典型接法：`LoadVideo` → 本节点 → `SaveVideo`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![ShuffleVideoTextDataset 端口与连线示意](/svg/ShuffleVideoTextDataset.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 同类节点

[打乱视频列表](/nodes/07/ShuffleVideoDataset.md)

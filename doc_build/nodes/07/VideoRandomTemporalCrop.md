> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 裁剪视频（时间随机）（VideoRandomTemporalCrop）

<div class="node-meta"><code>VideoRandomTemporalCrop</code><span>video/transform</span><span>角色：视频处理</span></div>

从输入视频中随机裁剪一段连续的帧。保留的帧数由 `length` 参数设置，起始位置使用 `seed` 参数随机选择。该节点以惰性方式运行，意味着在输出被下游使用之前不会处理整个视频。

## 参数

| 参数       | 类型         | 默认 / 范围    | 说明                                      |
| -------- | ---------- | ---------- | --------------------------------------- |
| `video`  | VIDEO · 视频 | —（连线输入）    | 视频对象，含帧序列与音频轨。                          |
| `length` | INT        | 1 \~ 99999 | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。           |
| `seed`   | INT        | ≥ 0        | 决定初始噪声。同种子 + 同参数可完全复现；换种子换构图。上限 2^64-1。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| video | VIDEO | 视频 |

## 怎么接

- **上游**：LoadVideo / CreateVideo
- **下游**：SaveVideo
- **接线**：输出 VIDEO 交给 SaveVideo；上游通常是 LoadVideo 或视频合成节点。

## 使用案例

属于「视频处理」类节点，向下游提供视频对象。从 `video`、`length`（16）、`seed`（0） 开始填就能跑起来。典型接法：`LoadVideo` → 本节点 → `SaveVideo`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![VideoRandomTemporalCrop 端口与连线示意](/svg/VideoRandomTemporalCrop.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 同类节点

[裁剪视频（时间）](/nodes/07/VideoTemporalCrop.md)

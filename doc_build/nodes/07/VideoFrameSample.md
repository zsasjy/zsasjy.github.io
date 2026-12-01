> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 采样视频帧（VideoFrameSample）

<div class="node-meta"><code>VideoFrameSample</code><span>video</span><span>角色：视频处理</span><span class="star">★ 常用节点</span></div>

`VideoFrameSample` 节点使用四种策略之一从视频中提取固定数量的帧。对于连续策略 "head" 和 "tail"，输出为惰性视频引用（帧不会被解码）；对于非连续策略 "uniform" 和 "random"，仅解码选定的帧。

## 参数

| 参数           | 类型         | 默认 / 范围                  | 说明                                      |
| ------------ | ---------- | ------------------------ | --------------------------------------- |
| `video`      | VIDEO · 视频 | —（连线输入）                  | 视频对象，含帧序列与音频轨。                          |
| `num_frames` | INT        | 1 \~ 9999                | —                                       |
| `strategy`   | COMBO      | uniform、head、tail、random | —                                       |
| `seed`       | INT        | ≥ 0                      | 决定初始噪声。同种子 + 同参数可完全复现；换种子换构图。上限 2^64-1。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| video | VIDEO | 视频 |

## 怎么接

- **上游**：LoadVideo / CreateVideo
- **下游**：SaveVideo
- **接线**：输出 VIDEO 交给 SaveVideo；上游通常是 LoadVideo 或视频合成节点。

## 使用案例

属于「视频处理」类节点，向下游提供视频对象。从 `video`、`num_frames`（16）、`strategy`（uniform） 开始填就能跑起来。典型接法：`LoadVideo` → 本节点 → `SaveVideo`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![VideoFrameSample 端口与连线示意](/svg/VideoFrameSample.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 同类节点

[ConcatenateVideo](/nodes/07/ConcatenateVideo.md) · [创建视频](/nodes/07/CreateVideo.md) · [帧插值](/nodes/07/FrameInterpolate.md) · [获取视频元素](/nodes/07/GetVideoComponents.md) · [加载视频](/nodes/07/LoadVideo.md) · [保存视频](/nodes/07/SaveVideo.md) · [保存WEBM](/nodes/07/SaveWEBM.md) · \[视频切片]\(/nodes/07/Video Slice) · [加载视频（来自文件夹）](/nodes/07/LoadVideoDataSetFromFolder.md) · [加载视频-文本（来自文件夹）](/nodes/07/LoadVideoTextDataSetFromFolder.md) · [裁剪视频](/nodes/07/VideoCrop.md) · [修剪视频（高级）](/nodes/07/VideoTrim.md)

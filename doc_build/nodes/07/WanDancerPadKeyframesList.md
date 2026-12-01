> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanDancerPadKeyframesList（WanDancerPadKeyframesList）

<div class="node-meta"><code>WanDancerPadKeyframesList</code><span>image/video</span><span>角色：图像处理</span></div>

此节点接收一个图像序列和可选的音轨，并将其分割成指定数量的填充片段。它旨在为视频生成准备关键帧序列，其中每个片段都被填充为一致的长度，并创建相应的遮罩来指示哪些帧是有效的。

## 参数

| 参数               | 类型         | 默认 / 范围    | 说明                  |
| ---------------- | ---------- | ---------- | ------------------- |
| `images`         | IMAGE · 图像 | —（连线输入）    | IMAGE 张量批次，可一次处理多张。 |
| `segment_length` | INT        | 1 \~ 10000 | —                   |
| `num_segments`   | INT        | 1 \~ 100   | —                   |
| `audio`          | AUDIO · 音频 | —（连线输入）    | AUDIO 波形数据。         |

## 输出

| 输出                 | 类型    | 说明 |
| ------------------ | ----- | -- |
| keyframes_sequence | IMAGE | 图像 |
| keyframes_mask     | MASK  | 遮罩 |
| audio_segment      | AUDIO | 音频 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`segment_length`（149）、`num_segments`（1） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![WanDancerPadKeyframesList 端口与连线示意](/svg/WanDancerPadKeyframesList.svg)

## 同类节点

[WanDancerPadKeyframes](/nodes/07/WanDancerPadKeyframes.md)

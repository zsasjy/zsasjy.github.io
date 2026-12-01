> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanDancerPadKeyframes（WanDancerPadKeyframes）

<div class="node-meta"><code>WanDancerPadKeyframes</code><span>image/video</span><span>角色：图像处理</span></div>

此节点为较长视频生成过程中的特定片段准备关键帧序列。它接收一批输入图像和一条音频轨道，根据音频时长计算完整视频应包含的总帧数，然后将输入图像作为关键帧分布到所选片段中，其余位置用空白帧填充。同时，它还会提取该片段对应的音频部分。

## 参数

| 参数               | 类型         | 默认 / 范围    | 说明                  |
| ---------------- | ---------- | ---------- | ------------------- |
| `images`         | IMAGE · 图像 | —（连线输入）    | IMAGE 张量批次，可一次处理多张。 |
| `segment_length` | INT        | 1 \~ 10000 | —                   |
| `segment_index`  | INT        | 0 \~ 100   | —                   |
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

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`segment_length`（149）、`segment_index`（0） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![WanDancerPadKeyframes 端口与连线示意](/svg/WanDancerPadKeyframes.svg)

## 同类节点

[WanDancerPadKeyframesList](/nodes/07/WanDancerPadKeyframesList.md)

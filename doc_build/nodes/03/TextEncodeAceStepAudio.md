> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 文本音频编码（AceStep）（TextEncodeAceStepAudio）

<div class="node-meta"><code>TextEncodeAceStepAudio</code><span>model/conditioning/ace</span><span>角色：条件编码</span></div>

TextEncodeAceStepAudio 节点通过将标签（tags）和歌词（lyrics）组合为 token 来处理用于音频条件化的文本输入，并使用可调节的歌词强度进行编码。该节点接收一个 CLIP 模型以及文本描述和歌词，将它们一起 tokenize，并生成适用于音频生成任务的条件化数据。该节点允许通过一个强度参数微调歌词的影响，该参数控制歌词对最终输出的作用程度。

## 参数

| 参数                | 类型           | 默认 / 范围             | 说明                       |
| ----------------- | ------------ | ------------------- | ------------------------ |
| `clip`            | CLIP · 文本编码器 | —（连线输入）             | 用于 tokenize 和编码的 CLIP 模型 |
| `tags`            | STRING       | 多行文本                | —                        |
| `lyrics`          | STRING       | 多行文本                | —                        |
| `lyrics_strength` | FLOAT        | 0.0 \~ 10.0，步长 0.01 | —                        |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`tags`（多行文本）、`lyrics`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![TextEncodeAceStepAudio 端口与连线示意](/svg/TextEncodeAceStepAudio.svg)

## 同类节点

[TextEncodeAceStepAudio1.5](/nodes/03/TextEncodeAceStepAudio1.5.md)

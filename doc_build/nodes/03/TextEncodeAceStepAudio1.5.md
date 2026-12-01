> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# TextEncodeAceStepAudio1.5（TextEncodeAceStepAudio1.5）

<div class="node-meta"><code>TextEncodeAceStepAudio1.5</code><span>model/conditioning/ace</span><span>角色：条件编码</span></div>

TextEncodeAceStepAudio1.5 节点用于准备与 AceStepAudio 1.5 模型配合使用的文本及音频相关元数据。它接收描述性标签、歌词和音乐参数，然后使用 CLIP 模型将其转换为适合音频生成的条件格式。

## 参数

| 参数                     | 类型           | 默认 / 范围                                   | 说明                                                           |
| ---------------------- | ------------ | ----------------------------------------- | ------------------------------------------------------------ |
| `clip`                 | CLIP · 文本编码器 | —（连线输入）                                   | 用于对输入文本进行分词和编码的 CLIP 模型。                                     |
| `tags`                 | STRING       | 多行文本                                      | 音频的描述性标签，如流派、情绪或乐器。支持多行输入和动态提示。                              |
| `lyrics`               | STRING       | 多行文本                                      | 音频曲目的歌词。支持多行输入和动态提示。                                         |
| `seed`                 | INT          | ≥ 0                                       | 用于可重复生成的随机种子值。带有 control_after_generate 控件。默认值：0。            |
| `bpm`                  | INT          | 10 \~ 300                                 | 生成音频的每分钟节拍数（BPM）。默认值：120。                                    |
| `duration`             | FLOAT        | 0.0 \~ 2000.0，步长 0.1                      | 所需音频时长（秒）。默认值：120.0。                                         |
| `timesignature`        | COMBO        | 2、3、4、6                                   | 音乐拍号。                                                        |
| `language`             | COMBO        | ar、az、bg、bn …共 41 项                       | 输入文本的语言。默认值："en"。                                            |
| `keyscale`             | COMBO        | C major、C# major、Db major、D major …共 34 项 | 音乐调性与音阶（大调或小调）。                                              |
| `generate_audio_codes` | BOOLEAN · 布尔 | true / false                              | 启用生成音频代码的 LLM。这可能较慢，但会提高生成音频的质量。如果为模型提供音频参考，请关闭此选项。默认值：True。 |
| `cfg_scale`            | FLOAT        | 0.0 \~ 100.0，步长 0.1                       | 无分类器引导尺度。值越高，输出越贴近提示词。默认值：2.0。                               |
| `temperature`          | FLOAT        | 0.0 \~ 2.0，步长 0.01                        | 采样温度。值越低，输出越确定。默认值：0.85。                                     |
| `top_p`                | FLOAT        | 0.0 \~ 2000.0，步长 0.01                     | 核采样概率（top-p）。默认值：0.9。                                        |
| `top_k`                | INT          | 0 \~ 100                                  | 需要考虑的最高概率词元数量（top-k）。默认值：0。                                  |
| `min_p`                | FLOAT        | 0.0 \~ 1.0，步长 0.001                       | 词元采样的最小概率阈值（min-p）。默认值：0.000。                                |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`tags`（多行文本）、`lyrics`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![TextEncodeAceStepAudio1.5 端口与连线示意](/svg/TextEncodeAceStepAudio1.5.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 同类节点

[文本音频编码（AceStep）](/nodes/03/TextEncodeAceStepAudio.md)

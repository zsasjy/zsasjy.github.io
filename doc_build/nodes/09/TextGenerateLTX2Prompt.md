> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# TextGenerateLTX2Prompt（TextGenerateLTX2Prompt）

<div class="node-meta"><code>TextGenerateLTX2Prompt</code><span>text</span><span>角色：文本工具</span></div>

TextGenerateLTX2Prompt 节点可将简短的用户提示词扩展为详细的音视频描述，适用于使用 LTX-2 系列视频模型生成视频。它会自动添加针对具体任务的系统指令，将格式化后的提示词发送给语言模型，并返回增强后的文本。当提供可选的参考图像时，节点会切换到图生视频模式，并以该图像的内容为起点来扩展提示词。 ### 通用输入

## 参数

| 参数                         | 类型                    | 默认 / 范围             | 说明                                                                                                                        |
| -------------------------- | --------------------- | ------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| `clip`                     | CLIP · 文本编码器          | —（连线输入）             | 用于文本编码的 CLIP 模型。节点会检查模型的 tokenizer 名称以选择匹配的指令：基于 Gemma 4 的模型使用 LTX-2.4 格式，其他模型使用 LTX-2 (Gemma 3) 格式。                      |
| `prompt`                   | STRING                | 多行文本                | 文本提示内容。                                                                                                                   |
| `max_length`               | INT                   | 1 \~ 32768          | 随机/限制范围上界。                                                                                                                |
| `sampling_mode`            | COMFY_DYNAMICCOMBO_V3 | —（连线输入）             | 由 SamplerCustom 输出的采样封装。                                                                                                  |
| `image`（选填）                | IMAGE · 图像            | —（连线输入）             | RGB 图像输入；尺寸不一致会被缩放或裁切。                                                                                                    |
| `video`（选填）                | IMAGE · 图像            | —（连线输入）             | 视频对象，含帧序列与音频轨。                                                                                                            |
| `audio`（选填）                | AUDIO · 音频            | —（连线输入）             | AUDIO 波形数据。                                                                                                               |
| `thinking`（选填）             | BOOLEAN · 布尔          | true / false        | 模型产生的推理块，已移除开头的 `<think>` 标签。模型未产生推理块时为空；对于 Gemma 4 模型，只有启用 `thinking` 时才会产生推理块。                                          |
| `use_default_template`（选填） | BOOLEAN · 布尔          | true / false        | 启用后，节点使用默认聊天模板进行格式化（默认：True）。高级设置。                                                                                        |
| `mtp`（选填）                  | COMBO                 | auto、off、2、3 …共 6 项 | 使用检查点的多 token 预测头进行投机解码。没有 MTP 权重时无效。`"auto"` 会自适应草稿深度，`"2"` 到 `"5"` 则固定草稿深度。采样输出仍保持正确分布，但对于相同种子与非 MTP 输出不同（默认：`"auto"`）。 |
| `system_prompt`（选填）        | STRING                | 文本                  | —                                                                                                                         |

## 输出

| 输出             | 类型     | 说明 |
| -------------- | ------ | -- |
| generated_text | STRING | 文本 |
| thinking       | STRING | 文本 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：CLIPTextEncode.text / SaveText / 其他文本节点
- **接线**：纯文本处理：上游接 PrimitiveString 或上一级文本节点，输出接 CLIPTextEncode 的 `text`、SaveText 或文件名参数，用来批量生成/改写提示词。

## 使用案例

从 `clip`、`prompt`（多行文本）、`max_length`（512） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `CLIPTextEncode.text`。输出类型是 STRING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![TextGenerateLTX2Prompt 端口与连线示意](/svg/TextGenerateLTX2Prompt.svg)

## 同类节点

[保存文本](/nodes/09/SaveText.md) · [文本前添加](/nodes/09/AddTextPrefix.md) · [文本后添加](/nodes/09/AddTextSuffix.md) · [构建 JSON 提示（Ideogram）](/nodes/09/BuildJsonPromptIdeogram.md) · [大小写转换器](/nodes/09/CaseConverter.md) · [数组转字符串](/nodes/09/ConvertArrayToString.md) · [字典转字符串](/nodes/09/ConvertDictionaryToString.md) · [从JSON提取字符串](/nodes/09/JsonExtractString.md) · [融合文本序列](/nodes/09/MergeTextLists.md) · [正则表达式提取](/nodes/09/RegexExtract.md) · [正则表达式匹配](/nodes/09/RegexMatch.md) · [正则表达式替换](/nodes/09/RegexReplace.md)

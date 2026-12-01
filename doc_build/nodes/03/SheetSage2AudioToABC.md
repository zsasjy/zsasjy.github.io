> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SheetSage2 音频转 ABC（SheetSage2AudioToABC）

<div class="node-meta"><code>SheetSage2AudioToABC</code><span>model/conditioning/yue2</span><span>角色：文本工具</span></div>

此节点将音乐中的人声与器乐旋律转写为 ABC 记谱法，这是一种基于文本的乐谱书写格式。它会分析所连接的音频，并以文本形式返回生成的记谱结果，随后可使用匹配的模式将其输入到 YuE2 Generate Music 节点。

## 参数

| 参数              | 类型            | 默认 / 范围     | 说明                                            |
| --------------- | ------------- | ----------- | --------------------------------------------- |
| `audio_encoder` | AUDIO_ENCODER | —（连线输入）     | 用于分析音频并生成 ABC 记谱法的音频编码器模型。                    |
| `audio`         | AUDIO · 音频    | —（连线输入）     | 要转写为 ABC 记谱法的音乐音频。                            |
| `mode`          | COMBO         | melody、full | 控制转写的内容。"full" 生成旋律与和弦；"melody" 仅生成旋律，推荐用于翻唱。 |

## 输出

| 输出  | 类型     | 说明 |
| --- | ------ | -- |
| abc | STRING | 文本 |

## 怎么接

- **上游**：AudioEncoderLoader
- **下游**：CLIPTextEncode.text / SaveText / 其他文本节点
- **接线**：纯文本处理：上游接 PrimitiveString 或上一级文本节点，输出接 CLIPTextEncode 的 `text`、SaveText 或文件名参数，用来批量生成/改写提示词。

## 使用案例

从 `audio_encoder`、`audio`、`mode`（melody、full） 开始填就能跑起来。典型接法：`AudioEncoderLoader` → 本节点 → `CLIPTextEncode.text`。输出类型是 STRING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SheetSage2AudioToABC 端口与连线示意](/svg/SheetSage2AudioToABC.svg)

## 同类节点

[YuE2 生成 ABC](/nodes/03/YuE2GenerateABC.md) · [YuE2 生成音乐](/nodes/03/YuE2GenerateMusic.md)

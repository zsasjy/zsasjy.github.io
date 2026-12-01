> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# YuE2 生成 ABC（YuE2GenerateABC）

<div class="node-meta"><code>YuE2GenerateABC</code><span>model/conditioning/yue2</span><span>角色：文本工具</span></div>

此节点使用 YuE2 文本与歌词模型，根据风格描述和歌词为歌曲生成 ABC 记谱。生成的 `abc` 输出可以连接到 YuE2 Generate Music 节点以生成音频。

## 参数

| 参数                   | 类型           | 默认 / 范围               | 说明                                      |
| -------------------- | ------------ | --------------------- | --------------------------------------- |
| `clip`               | CLIP · 文本编码器 | —（连线输入）               | 用于对风格和歌词进行分词并生成 ABC 记谱的 YuE2 模型。        |
| `style`              | STRING       | 多行文本                  | 描述歌曲音乐风格的文本。支持多行输入和动态提示词。               |
| `lyrics`             | STRING       | 多行文本                  | 包含歌曲歌词的文本。支持多行输入和动态提示词。                 |
| `seed`               | INT          | ≥ 0                   | 决定初始噪声。同种子 + 同参数可完全复现；换种子换构图。上限 2^64-1。 |
| `mode`               | COMBO        | full、melody           | —                                       |
| `max_abc_tokens`     | INT          | 1 \~ 20000            | 为 ABC 记谱生成的最大 token 数量。默认值：8192。高级设置。   |
| `temperature`        | FLOAT        | 0.0 \~ 5.0，步长 0.05    | 控制生成 token 的随机性。值越高，输出越多样。默认值：0.7。高级设置。 |
| `top_p`              | FLOAT        | 0.01 \~ 1.0，步长 0.01   | 核采样阈值；仅考虑累计概率在该阈值内的 token。默认值：0.9。高级设置。 |
| `top_k`              | INT          | 1 \~ 32768            | 将 token 选择限制为概率最高的 K 个。默认值：30。高级设置。     |
| `repetition_penalty` | FLOAT        | 0.01 \~ 10.0，步长 0.005 | 生成过程中对重复 token 施加的惩罚。默认值：1.005。高级设置。    |
| `penalty_window`     | INT          | 1 \~ 20000            | 用于惩罚重复的最近 ABC token 数量。默认值：100。高级设置。    |

## 输出

| 输出  | 类型     | 说明 |
| --- | ------ | -- |
| abc | STRING | 文本 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：CLIPTextEncode.text / SaveText / 其他文本节点
- **接线**：纯文本处理：上游接 PrimitiveString 或上一级文本节点，输出接 CLIPTextEncode 的 `text`、SaveText 或文件名参数，用来批量生成/改写提示词。

## 使用案例

从 `clip`、`style`（多行文本）、`lyrics`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `CLIPTextEncode.text`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![YuE2GenerateABC 端口与连线示意](/svg/YuE2GenerateABC.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 同类节点

[SheetSage2 音频转 ABC](/nodes/03/SheetSage2AudioToABC.md) · [YuE2 生成音乐](/nodes/03/YuE2GenerateMusic.md)

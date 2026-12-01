> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# GLIGEN文本框应用（GLIGENTextBoxApply）

<div class="node-meta"><code>GLIGENTextBoxApply</code><span>model/conditioning/gligen</span><span>角色：条件修饰</span><span class="star">★ 常用节点</span></div>

`GLIGENTextBoxApply` 节点旨在将基于文本的条件信息集成到生成模型的输入中，具体通过应用文本框参数并使用 CLIP 模型对其进行编码。此过程通过空间和文本信息丰富条件信息，从而促进更精确且更具上下文感知能力的生成。

## 参数

| 参数                     | 类型                | 默认 / 范围         | 说明                                                   |
| ---------------------- | ----------------- | --------------- | ---------------------------------------------------- |
| `conditioning_to`      | CONDITIONING · 条件 | —（连线输入）         | 被叠加/替换的条件。                                           |
| `clip`                 | CLIP · 文本编码器      | —（连线输入）         | 用于将提供的文本编码为生成模型可用格式的 CLIP 模型。它对于将文本信息转换为兼容的条件格式至关重要。 |
| `gligen_textbox_model` | GLIGEN            | —（连线输入）         | —                                                    |
| `text`                 | STRING            | 多行文本            | 要叠加的文字内容。                                            |
| `width`                | INT               | 8 \~ 16384，步长 8 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。         |
| `height`               | INT               | 8 \~ 16384，步长 8 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                 |
| `x`                    | INT               | 0 \~ 16384，步长 8 | 生成图像中文本框左上角的 x 坐标。它指定了文本框的水平位置。                      |
| `y`                    | INT               | 0 \~ 16384，步长 8 | 生成图像中文本框左上角的 y 坐标。它指定了文本框的垂直位置。                      |

## 输出

| 输出 | 类型           | 说明 |
| -- | ------------ | -- |
| 条件 | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `conditioning_to`、`clip`、`gligen_textbox_model` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![GLIGENTextBoxApply 端口与连线示意](/svg/GLIGENTextBoxApply.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

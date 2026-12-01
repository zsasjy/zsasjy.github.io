> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# TextEncodeBooguEdit（TextEncodeBooguEdit）

<div class="node-meta"><code>TextEncodeBooguEdit</code><span>model/conditioning/boogu</span><span>角色：条件编码</span></div>

此节点为使用 Boogu 进行图像编辑准备 conditioning。它处理参考图像以生成正向和负向 conditioning 输出。参考图像被使用两次：来自图像的视觉 tokens 仅添加到正向 conditioning 中以增强编辑指令，而 VAE 参考潜空间则同时添加到正向和负向 conditioning 中，使其在 CFG 下相互抵消，从而保留原始图像特征；分词器会根据是否存在图像和空负向提示词自动选择合适的系统提示词。

## 参数

| 参数                | 类型                | 默认 / 范围 | 说明                                                  |
| ----------------- | ----------------- | ------- | --------------------------------------------------- |
| `clip`            | CLIP · 文本编码器      | —（连线输入） | 用于文本编码的 CLIP 模型                                     |
| `prompt`          | STRING            | 多行文本    | 描述所需编辑的文本提示。支持多行文本和动态提示词。                           |
| `negative_prompt` | STRING            | 多行文本    | 描述编辑中需避免内容的文本提示。可留空以放弃负向 conditioning。高级参数。         |
| `vae`             | VAE · 自编码器        | —（连线输入） | 用于将参考图像编码为潜空间的 VAE 模型。需要用于向 conditioning 输出添加参考潜空间。 |
| `images`          | COMFY_AUTOGROW_V3 | —（连线输入） | 待编辑的参考图像。Boogu 每个样本聚焦于一个参考图像；允许多个。                  |

## 输出

| 输出       | 类型           | 说明 |
| -------- | ------------ | -- |
| positive | CONDITIONING | 条件 |
| negative | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`prompt`（多行文本）、`negative_prompt`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![TextEncodeBooguEdit 端口与连线示意](/svg/TextEncodeBooguEdit.svg)

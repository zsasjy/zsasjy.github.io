> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 文本编码（Hunyuan视频_图像到视频）（TextEncodeHunyuanVideo_ImageToVideo）

<div class="node-meta"><code>TextEncodeHunyuanVideo_ImageToVideo</code><span>model/conditioning/hunyuan video</span><span>角色：条件编码</span></div>

TextEncodeHunyuanVideo_ImageToVideo 节点通过将文本提示与参考图像的视觉信息相结合，为图像转视频生成创建条件数据。它使用 CLIP 模型同时处理文本和来自 CLIP 视觉输出的图像嵌入，然后根据 `image_interleave` 设置生成融合这两种来源的 token。

## 参数

| 参数                   | 类型                 | 默认 / 范围  | 说明                       |
| -------------------- | ------------------ | -------- | ------------------------ |
| `clip`               | CLIP · 文本编码器       | —（连线输入）  | 用于分词和编码的 CLIP 模型。        |
| `clip_vision_output` | CLIP_VISION_OUTPUT | —（连线输入）  | 把提示词编码成条件的文本塔，必须与模型家族匹配。 |
| `prompt`             | STRING             | 多行文本     | 文本提示内容。                  |
| `image_interleave`   | INT                | 1 \~ 512 | RGB 图像输入；尺寸不一致会被缩放或裁切。   |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`clip_vision_output`、`prompt`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![TextEncodeHunyuanVideo_ImageToVideo 端口与连线示意](/svg/TextEncodeHunyuanVideo_ImageToVideo.svg)

## 同类节点

[图像到视频（Hunyuan）](/nodes/03/HunyuanImageToVideo.md) · [HunyuanRefinerLatent](/nodes/03/HunyuanRefinerLatent.md) · [图像到视频（Hunyuan Video 15 ）](/nodes/03/HunyuanVideo15ImageToVideo.md) · [Hunyuan Video 15超分辨率](/nodes/03/HunyuanVideo15SuperResolution.md)

> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanFunControl视频（WanFunControlToVideo）

<div class="node-meta"><code>WanFunControlToVideo</code><span>model/conditioning/wan/fun control</span><span>角色：图像编码</span></div>

此节点用于支持阿里巴巴万Fun Control视频生成模型，在[此提交](https://github.com/comfyanonymous/ComfyUI/commit/3661c833bcc41b788a7c9f0e7bc48524f8ee5f82)之后添加。 - **目的：** 使用Wan 2.1 Fun Control模型准备视频生成所需的调节信息。 WanFunControlToVideo节点是ComfyUI的一个扩展，旨在支持Wan Fun Control模型进行视频生成，目标是利用WanFun控制来创建视频。 该节点作为关键调节信息的准备点，并初始化潜在空间的中心点，使用Wan 2.1 Fun模型引导后续的视频生成过程。节点名称清晰地表明了其功能：它接受各种输入，并将其转换为适合在WanFun框架内控制视频生成的格式。 该节点在ComfyUI节点层级中的位置表明，它在视频生成流程的早期阶段运行，专注于在实际采样或解码视频帧之前处理调节信号。

## 参数

| 参数                       | 类型                 | 默认 / 范围           | 说明                                                 |
| ------------------------ | ------------------ | ----------------- | -------------------------------------------------- |
| `positive`               | CONDITIONING · 条件  | —（连线输入）           | 你希望出现的内容，来自 CLIPTextEncode。                        |
| `negative`               | CONDITIONING · 条件  | —（连线输入）           | 你不希望出现的内容，CFG>1 时才生效。                              |
| `vae`                    | VAE · 自编码器         | —（连线输入）           | 需要与Wan 2.1 Fun模型系列兼容的VAE（变分自编码器）模型，用于编码和解码图像/视频数据。 |
| `width`                  | INT                | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。       |
| `height`                 | INT                | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。               |
| `length`                 | INT                | 1 \~ 16384，步长 4   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                      |
| `batch_size`             | INT                | 1 \~ 4096         | 一次生成的图片数量，显存占用线性增长。                                |
| `clip_vision_output`（选填） | CLIP_VISION_OUTPUT | —（连线输入）           | 把提示词编码成条件的文本塔，必须与模型家族匹配。                           |
| `start_image`（选填）        | IMAGE · 图像         | —（连线输入）           | 区间起始，可为负。                                          |
| `control_video`（选填）      | IMAGE · 图像         | —（连线输入）           | —                                                  |

## 输出

| 输出       | 类型           | 说明  |
| -------- | ------------ | --- |
| positive | CONDITIONING | 条件  |
| negative | CONDITIONING | 条件  |
| latent   | LATENT       | 潜空间 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`vae` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![WanFunControlToVideo 端口与连线示意](/svg/WanFunControlToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[Wan22FunControl视频](/nodes/03/Wan22FunControlToVideo.md)

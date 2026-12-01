> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# VOIDWarpedNoise（VOIDWarpedNoise）

<div class="node-meta"><code>VOIDWarpedNoise</code><span>model/latent/void</span><span>角色：图像编码</span></div>

为 VOID 视频细化过程的第二遍生成时间相关噪声。它接收 Pass 1 输出视频，并沿光流向量对高斯噪声进行变形，使噪声与视频内容一致地移动。得到的变形噪声用作 Pass 2 的起始 latent，从而改善最终输出的时间一致性。

## 参数

| 参数             | 类型           | 默认 / 范围          | 说明                                                                    |
| -------------- | ------------ | ---------------- | --------------------------------------------------------------------- |
| `optical_flow` | OPTICAL_FLOW | —（连线输入）          | 来自 OpticalFlowLoader 的光流模型（RAFT-large）。                               |
| `video`        | IMAGE · 图像   | —（连线输入）          | Pass 1 输出视频帧 \[T, H, W, 3]。                                           |
| `width`        | INT          | 16 \~ 16384，步长 8 | 目标宽度（像素，默认值：672）。输入视频会在生成噪声前缩放到该宽度，latent 宽度按 `width` ÷ 8 得出。         |
| `height`       | INT          | 16 \~ 16384，步长 8 | 目标高度（像素，默认值：384）。输入视频会在生成噪声前缩放到该高度，latent 高度按 `height` ÷ 8 得出。        |
| `length`       | INT          | 1 \~ 16384       | 像素帧数。向下取整以使 `latent_t` 为偶数（`patch_size_t=2` 要求），例如 49 会变为 45（默认值：45）。 |
| `batch_size`   | INT          | 1 \~ 64          | 要生成的相同变形噪声序列数量（默认值：1）。生成的噪声会沿批次维度重复这么多次。                              |

## 输出

| 输出           | 类型     | 说明  |
| ------------ | ------ | --- |
| warped_noise | LATENT | 潜空间 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEDecode / 下一段采样
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `optical_flow`、`video`、`width`（672） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![VOIDWarpedNoise 端口与连线示意](/svg/VOIDWarpedNoise.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[VOIDWarpedNoiseSource](/nodes/04/VOIDWarpedNoiseSource.md)

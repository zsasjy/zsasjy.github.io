> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 空Latent图像（Flux2）（EmptyFlux2LatentImage）

<div class="node-meta"><code>EmptyFlux2LatentImage</code><span>model/latent/flux</span><span>角色：潜空间创建</span><span class="star">★ 常用节点</span></div>

Empty Flux 2 Latent 节点创建一个填充为零的空白潜在表示。它用作 Flux 模型去噪过程的起点。潜在维度取自输入的 `width` 和 `height`，并分别除以 16。

## 参数

| 参数           | 类型  | 默认 / 范围           | 说明                                   |
| ------------ | --- | ----------------- | ------------------------------------ |
| `width`      | INT | 16 \~ 16384，步长 16 | 要生成的最终图像的宽度。潜在宽度将为该值除以 16。默认值为 1024。 |
| `height`     | INT | 16 \~ 16384，步长 16 | 要生成的最终图像的高度。潜在高度将为该值除以 16。默认值为 1024。 |
| `batch_size` | INT | 1 \~ 4096         | 在单个批次中生成的潜在样本数量。默认值为 1。              |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：—
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `width`（1024）、`height`（1024）、`batch_size`（1） 开始填就能跑起来。输出通常接 `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![EmptyFlux2LatentImage 端口与连线示意](/svg/EmptyFlux2LatentImage.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

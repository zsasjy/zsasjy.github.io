> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 空Latent图像（Hunyuan3Dv2）（EmptyLatentHunyuan3Dv2）

<div class="node-meta"><code>EmptyLatentHunyuan3Dv2</code><span>model/latent/hunyuan 3d</span><span>角色：潜空间创建</span></div>

此节点为 Hunyuan3Dv2 3D 生成模型创建一批空的（全零）潜空间样本。它会生成形状正确的潜空间张量，作为 3D 生成工作流的起点，并将该潜空间标记为 "hunyuan3dv2" 类型。

## 参数

| 参数           | 类型  | 默认 / 范围   | 说明                  |
| ------------ | --- | --------- | ------------------- |
| `resolution` | INT | 1 \~ 8192 | —                   |
| `batch_size` | INT | 1 \~ 4096 | 一次生成的图片数量，显存占用线性增长。 |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：—
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `resolution`（3072）、`batch_size`（1） 开始填就能跑起来。输出通常接 `VAEDecode`。注意：批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 端口与连线示意

![EmptyLatentHunyuan3Dv2 端口与连线示意](/svg/EmptyLatentHunyuan3Dv2.svg)

## 实战提示

- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[VAE解码（Hunyuan3D）](/nodes/04/VAEDecodeHunyuan3D.md)

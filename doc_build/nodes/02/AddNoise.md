> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 添加噪波（AddNoise）

<div class="node-meta"><code>AddNoise</code><span>model/sampling/noise</span><span>角色：采样器</span><span class="star">★ 常用节点</span></div>

此节点使用指定的噪声生成器和 sigma 值向潜空间图像添加受控噪声。它通过模型的采样系统处理输入，根据给定的 sigma 范围应用适当的噪声缩放，并返回添加噪声后的新潜空间表示。此节点目前被标记为实验性。

## 参数

| 参数             | 类型           | 默认 / 范围 | 说明                                                                                                                  |
| -------------- | ------------ | ------- | ------------------------------------------------------------------------------------------------------------------- |
| `model`        | MODEL · 扩散模型 | —（连线输入） | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。                                                            |
| `noise`        | NOISE · 噪声   | —（连线输入） | 需接入 RandomNoise / DisableNoise 等噪声节点，自定义采样流程必填。                                                                     |
| `sigmas`       | SIGMAS · 调度表 | —（连线输入） | 控制噪声缩放强度的 sigma 值。如果为空，节点将返回未修改的原始潜空间图像。当提供多个 sigma 值时，噪声缩放值将计算为第一个和最后一个 sigma 值之间的绝对差值。当仅提供一个 sigma 值时，该值将直接用作缩放值。 |
| `latent_image` | LATENT · 潜空间 | —（连线输入） | 采样起点；图生图时来自 VAEEncode。                                                                                              |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：VAEDecode / 下一段采样
- **接线**：采样是整条链的核心：把 `model`、`latent_image`、`sigmas`、`noise` 全部接齐，输出 `LATENT`(LATENT) 交给 VAEDecode；想分两段精修时，把第一段的输出接给第二段的 latent 输入。

## 使用案例

属于「采样器」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `model`、`noise`、`sigmas` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![AddNoise 端口与连线示意](/svg/AddNoise.svg)

## 同类节点

[禁用噪波](/nodes/02/DisableNoise.md) · [随机噪波](/nodes/02/RandomNoise.md)

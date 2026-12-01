> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 自定义采样器（SamplerCustom）

<div class="node-meta"><code>SamplerCustom</code><span>model/sampling/custom</span><span>角色：采样器</span><span class="star">★ 常用节点</span></div>

SamplerCustom 节点旨在为各种应用提供灵活且可定制的采样机制。它使用户能够根据自身特定需求选择和配置不同的采样策略，从而增强采样过程的适应性和效率。

## 参数

| 参数             | 类型                | 默认 / 范围             | 说明                                                       |
| -------------- | ----------------- | ------------------- | -------------------------------------------------------- |
| `model`        | MODEL · 扩散模型      | —（连线输入）             | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `add_noise`    | BOOLEAN · 布尔      | true / false        | enable 向 latent 注入初始噪声；图生图想完全保留原图时应 disable。             |
| `noise_seed`   | INT               | ≥ 0                 | 为加噪节点指定种子，配合「生成后控制」可批量出图。                                |
| `cfg`          | FLOAT             | 0.0 \~ 100.0，步长 0.1 | 'cfg' 输入类型设置采样过程的配置，允许对采样参数和行为进行微调。                      |
| `positive`     | CONDITIONING · 条件 | —（连线输入）             | 你希望出现的内容，来自 CLIPTextEncode。                              |
| `negative`     | CONDITIONING · 条件 | —（连线输入）             | 你不希望出现的内容，CFG>1 时才生效。                                    |
| `sampler`      | SAMPLER · 采样器对象   | —（连线输入）             | 由 KSamplerSelect 提供。                                     |
| `sigmas`       | SIGMAS · 调度表      | —（连线输入）             | 'sigmas' 输入类型定义了采样过程中使用的噪声水平，影响样本空间的探索程度以及输出的多样性。        |
| `latent_image` | LATENT · 潜空间      | —（连线输入）             | 采样起点；图生图时来自 VAEEncode。                                   |

## 输出

| 输出              | 类型     | 说明  |
| --------------- | ------ | --- |
| output          | LATENT | 潜空间 |
| denoised_output | LATENT | 潜空间 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：VAEDecode / 下一段采样
- **接线**：采样是整条链的核心：把 `model`、`positive`、`negative`、`latent_image`、`sampler`、`sigmas` 全部接齐，输出 `output`(LATENT) 交给 VAEDecode；想分两段精修时，把第一段的输出接给第二段的 latent 输入。

## 使用案例

属于「采样器」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `model`、`add_noise`（True）、`noise_seed`（0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `VAEDecode`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![SamplerCustom 端口与连线示意](/svg/SamplerCustom.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。
- CFG 与步数是耦合的：CFG 拉高通常要配更多步数，否则容易过曝或糊。

## 同类节点

[自定义采样器（高级）](/nodes/02/SamplerCustomAdvanced.md) · [自适应投影引导](/nodes/02/APG.md)

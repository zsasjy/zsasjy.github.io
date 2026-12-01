> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# K采样器（KSampler）

<div class="node-meta"><code>KSampler</code><span>model/sampling</span><span>角色：采样器</span><span class="star">★ 常用节点</span></div>

KSampler 的工作原理如下：它根据特定模型以及正向和负向条件，修改所提供的原始潜空间图像信息。 首先，根据设定的 **seed**（种子）和 **denoise**（去噪强度），向原始图像数据添加噪声，然后将预设的 **Model**（模型）与 **positive**（正向）和 **negative**（负向）引导条件结合，输入以生成图像。

## 参数

| 参数             | 类型                | 默认 / 范围                                                           | 说明                                                        |
| -------------- | ----------------- | ----------------------------------------------------------------- | --------------------------------------------------------- |
| `model`        | MODEL · 扩散模型      | —（连线输入）                                                           | 用于去噪过程的输入模型                                               |
| `seed`         | INT               | ≥ 0                                                               | 决定初始噪声。同种子 + 同参数可完全复现；换种子换构图。上限 2^64-1。                   |
| `steps`        | INT               | 1 \~ 10000                                                        | 去噪迭代次数。SD1.5 常用 20-30，SDXL 25-35，Flux/Qwen 20-30；过高收益递减。  |
| `cfg`          | FLOAT             | 0.0 \~ 100.0，步长 0.1                                               | 控制生成图像与输入条件的匹配程度，建议值为 6-8                                 |
| `sampler_name` | COMBO             | euler、euler_cfg_pp、euler_ancestral、euler_ancestral_cfg_pp …共 41 项 | 决定去噪算法。dpmpp_2m / euler_ancestral 最常用；dpmpp_3m_sde 细节多但慢。 |
| `scheduler`    | COMBO             | simple、sgm_uniform、karras、exponential …共 9 项                      | 决定每步噪声水平。karras、normal、beta、sgm_uniform 常用；karras 低步数表现好。 |
| `positive`     | CONDITIONING · 条件 | —（连线输入）                                                           | 引导去噪的正向条件，即你希望在图像中出现的内容                                   |
| `negative`     | CONDITIONING · 条件 | —（连线输入）                                                           | 引导去噪的负向条件，即你不希望在图像中出现的内容                                  |
| `latent_image` | LATENT · 潜空间      | —（连线输入）                                                           | 用于去噪的潜空间图像                                                |
| `denoise`      | FLOAT             | 0.0 \~ 1.0，步长 0.01                                                | 1.0 = 完全重绘；0.4-0.6 图生图保留原构图；局部重绘常用 0.6-0.85。              |

## 输出

| 输出  | 类型     | 说明  |
| --- | ------ | --- |
| 潜空间 | LATENT | 潜空间 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：VAEDecode / 下一段采样
- **接线**：采样是整条链的核心：把 `model`、`positive`、`negative`、`latent_image` 全部接齐，输出 `LATENT`(LATENT) 交给 VAEDecode；想分两段精修时，把第一段的输出接给第二段的 latent 输入。

## 使用案例

整张图的「画」都发生在这里。四个输入缺一不可：`model`、`positive`、`negative`、`latent_image`。

调参有一个固定顺序，别乱试：

1. 先固定 `seed`，只改 `steps` 看细节够不够（20\~30 之间找）；
2. 再改 `cfg` 看和提示词的贴合度（6\~8，超过 9 会发灰）；
3. 最后换 `sampler_name` + `scheduler` 组合（`dpmpp_2m` + `karras` 最稳）；
4. `denoise` 只在图生图里动，文生图必须保持 1.0。

同一个 seed 下，改一个参数跑一张，才能知道是谁在起作用。

## 端口与连线示意

![KSampler 端口与连线示意](/svg/KSampler.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。
- CFG 与步数是耦合的：CFG 拉高通常要配更多步数，否则容易过曝或糊。

## 同类节点

[K采样器（高级）](/nodes/02/KSamplerAdvanced.md)

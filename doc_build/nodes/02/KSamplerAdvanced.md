> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# K采样器（高级）（KSamplerAdvanced）

<div class="node-meta"><code>KSamplerAdvanced</code><span>model/sampling</span><span>角色：采样器</span><span class="star">★ 常用节点</span></div>

KSamplerAdvanced 节点旨在通过提供高级配置和技术来增强采样过程。它旨在为从模型生成样本提供更复杂的选项，从而改进基础 KSampler 的功能。

## 参数

| 参数                           | 类型                | 默认 / 范围                                                           | 说明                                                        |
| ---------------------------- | ----------------- | ----------------------------------------------------------------- | --------------------------------------------------------- |
| `model`                      | MODEL · 扩散模型      | —（连线输入）                                                           | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。  |
| `add_noise`                  | COMBO             | enable、disable                                                    | enable 向 latent 注入初始噪声；图生图想完全保留原图时应 disable。              |
| `noise_seed`                 | INT               | ≥ 0                                                               | 为加噪节点指定种子，配合「生成后控制」可批量出图。                                 |
| `steps`                      | INT               | 1 \~ 10000                                                        | 去噪迭代次数。SD1.5 常用 20-30，SDXL 25-35，Flux/Qwen 20-30；过高收益递减。  |
| `cfg`                        | FLOAT             | 0.0 \~ 100.0，步长 0.1                                               | 控制条件因子，影响采样的方向和空间。                                        |
| `sampler_name`               | COMBO             | euler、euler_cfg_pp、euler_ancestral、euler_ancestral_cfg_pp …共 41 项 | 决定去噪算法。dpmpp_2m / euler_ancestral 最常用；dpmpp_3m_sde 细节多但慢。 |
| `scheduler`                  | COMBO             | simple、sgm_uniform、karras、exponential …共 9 项                      | 决定每步噪声水平。karras、normal、beta、sgm_uniform 常用；karras 低步数表现好。 |
| `positive`                   | CONDITIONING · 条件 | —（连线输入）                                                           | 你希望出现的内容，来自 CLIPTextEncode。                               |
| `negative`                   | CONDITIONING · 条件 | —（连线输入）                                                           | 你不希望出现的内容，CFG>1 时才生效。                                     |
| `latent_image`               | LATENT · 潜空间      | —（连线输入）                                                           | 采样起点；图生图时来自 VAEEncode。                                    |
| `start_at_step`              | INT               | 0 \~ 10000                                                        | 从第几步开始参与采样，配合 end_at_step 做分段采样/低步数精修。                    |
| `end_at_step`                | INT               | 0 \~ 10000                                                        | 在第几步停止，10000 表示跑完。两步法放大常在 0.5 处切换。                        |
| `return_with_leftover_noise` | COMBO             | disable、enable                                                    | disable 得到干净结果；enable 得到带噪 latent，交给下一段采样继续去噪。            |

## 输出

| 输出  | 类型     | 说明  |
| --- | ------ | --- |
| 潜空间 | LATENT | 潜空间 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：VAEDecode / 下一段采样
- **接线**：采样是整条链的核心：把 `model`、`positive`、`negative`、`latent_image` 全部接齐，输出 `LATENT`(LATENT) 交给 VAEDecode；想分两段精修时，把第一段的输出接给第二段的 latent 输入。

## 使用案例

比 `KSampler` 多两个控制项：`add_noise` 和 `start_at_step` / `end_at_step`。

用途是**拆分采样**：第一段跑 0~~15 步，第二段接着跑 15~~30 步，中间可以插入别的处理（比如换模型、加细节 LoRA）。

`add_noise` 在第二段要设为 `disable`，否则会把前面的结果重新打散。普通出图用 `KSampler` 就够了。

## 端口与连线示意

![KSamplerAdvanced 端口与连线示意](/svg/KSamplerAdvanced.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。
- CFG 与步数是耦合的：CFG 拉高通常要配更多步数，否则容易过曝或糊。

## 同类节点

[K采样器](/nodes/02/KSampler.md)

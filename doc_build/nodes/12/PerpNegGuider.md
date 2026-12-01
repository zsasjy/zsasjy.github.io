> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# PerpNeg引导器（PerpNegGuider）

<div class="node-meta"><code>PerpNegGuider</code><span>experimental</span><span>角色：引导器</span></div>

PerpNegGuider 节点创建了一个引导系统，用于通过垂直负向条件控制图像生成。它接收正向、负向和空条件输入，并应用专门的引导算法来引导生成过程。此节点专为实验测试而设计，可精细控制引导强度和负向缩放。

## 参数

| 参数                   | 类型                | 默认 / 范围              | 说明                                                       |
| -------------------- | ----------------- | -------------------- | -------------------------------------------------------- |
| `model`              | MODEL · 扩散模型      | —（连线输入）              | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `positive`           | CONDITIONING · 条件 | —（连线输入）              | 你希望出现的内容，来自 CLIPTextEncode。                              |
| `negative`           | CONDITIONING · 条件 | —（连线输入）              | 你不希望出现的内容，CFG>1 时才生效。                                    |
| `empty_conditioning` | CONDITIONING · 条件 | —（连线输入）              | —                                                        |
| `cfg`                | FLOAT             | 0.0 \~ 100.0，步长 0.1  | 无分类器引导尺度，控制条件对生成的影响强度（默认值：8.0）                           |
| `neg_scale`          | FLOAT             | 0.0 \~ 100.0，步长 0.01 | —                                                        |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| GUIDER | GUIDER | 引导器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：SamplerCustomAdvanced
- **接线**：把模型与条件封装成 GUIDER：MODEL 接 `model`、条件接 `positive`/`negative`，输出接 SamplerCustomAdvanced 的 `guider`，用来实现双模型、跳过 CFG 等特殊引导。

## 使用案例

从 `model`、`positive`、`negative` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `SamplerCustomAdvanced`。注意：CFG 与步数是耦合的：CFG 拉高通常要配更多步数，否则容易过曝或糊。

## 端口与连线示意

![PerpNegGuider 端口与连线示意](/svg/PerpNegGuider.svg)

## 实战提示

- CFG 与步数是耦合的：CFG 拉高通常要配更多步数，否则容易过曝或糊。

## 同类节点

[差异扩散DifferentialDiffusion](/nodes/12/DifferentialDiffusion.md) · [保存LoRA](/nodes/12/LoraSave.md) · [SAG自注意力引导](/nodes/12/SelfAttentionGuidance.md) · [Torch编译模型](/nodes/12/TorchCompileModel.md) · [Flux KV 缓存](/nodes/12/FluxKVCache.md) · [FreSca](/nodes/12/FreSca.md) · [混合Latent](/nodes/12/LatentBlend.md) · [真寻太可爱了，她应该有个更好的引导功能！！(。・ω・。)](/nodes/12/Mahiro.md) · [Perp-Neg（已弃用，使用PerpNegGuider）](/nodes/12/PerpNeg.md) · [EuleCFG++采样器](/nodes/12/SamplerEulerCFGpp.md)

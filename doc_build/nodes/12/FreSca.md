> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# FreSca（FreSca）

<div class="node-meta"><code>FreSca</code><span>experimental</span><span>角色：模型补丁</span></div>

FreSca 节点在采样过程中对引导信号应用频率相关的缩放。它通过傅里叶滤波将引导信号分离为低频和高频分量，然后对每个频率范围应用不同的缩放因子，最后重新组合。这使得能够更精细地控制引导对生成输出不同方面的影响。

## 参数

| 参数            | 类型           | 默认 / 范围         | 说明                                                       |
| ------------- | ------------ | --------------- | -------------------------------------------------------- |
| `model`       | MODEL · 扩散模型 | —（连线输入）         | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `scale_low`   | FLOAT        | 0 \~ 10，步长 0.01 | 整体缩放比例。                                                  |
| `scale_high`  | FLOAT        | 0 \~ 10，步长 0.01 | 整体缩放比例。                                                  |
| `freq_cutoff` | INT          | 1 \~ 10000      | —                                                        |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`scale_low`（1.0）、`scale_high`（1.25） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![FreSca 端口与连线示意](/svg/FreSca.svg)

## 同类节点

[差异扩散DifferentialDiffusion](/nodes/12/DifferentialDiffusion.md) · [保存LoRA](/nodes/12/LoraSave.md) · [SAG自注意力引导](/nodes/12/SelfAttentionGuidance.md) · [Torch编译模型](/nodes/12/TorchCompileModel.md) · [Flux KV 缓存](/nodes/12/FluxKVCache.md) · [混合Latent](/nodes/12/LatentBlend.md) · [真寻太可爱了，她应该有个更好的引导功能！！(。・ω・。)](/nodes/12/Mahiro.md) · [Perp-Neg（已弃用，使用PerpNegGuider）](/nodes/12/PerpNeg.md) · [PerpNeg引导器](/nodes/12/PerpNegGuider.md) · [EuleCFG++采样器](/nodes/12/SamplerEulerCFGpp.md)

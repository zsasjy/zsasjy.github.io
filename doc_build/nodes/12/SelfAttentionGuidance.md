> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SAG自注意力引导（SelfAttentionGuidance）

<div class="node-meta"><code>SelfAttentionGuidance</code><span>experimental</span><span>角色：模型补丁</span><span class="star">★ 常用节点</span></div>

自注意力引导节点通过在采样过程中修改注意力机制，对扩散模型施加引导。它会捕获无条件去噪步骤中的注意力分数，并利用这些分数创建模糊引导图，从而影响最终输出。该技术通过利用模型自身的注意力模式来引导生成过程。

## 参数

| 参数           | 类型           | 默认 / 范围             | 说明                                                       |
| ------------ | ------------ | ------------------- | -------------------------------------------------------- |
| `model`      | MODEL · 扩散模型 | —（连线输入）             | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `scale`      | FLOAT        | -2.0 \~ 5.0，步长 0.01 | 整体缩放比例。                                                  |
| `blur_sigma` | FLOAT        | 0.0 \~ 10.0，步长 0.1  | —                                                        |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`scale`（0.5）、`blur_sigma`（2.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SelfAttentionGuidance 端口与连线示意](/svg/SelfAttentionGuidance.svg)

## 同类节点

[差异扩散DifferentialDiffusion](/nodes/12/DifferentialDiffusion.md) · [保存LoRA](/nodes/12/LoraSave.md) · [Torch编译模型](/nodes/12/TorchCompileModel.md) · [Flux KV 缓存](/nodes/12/FluxKVCache.md) · [FreSca](/nodes/12/FreSca.md) · [混合Latent](/nodes/12/LatentBlend.md) · [真寻太可爱了，她应该有个更好的引导功能！！(。・ω・。)](/nodes/12/Mahiro.md) · [Perp-Neg（已弃用，使用PerpNegGuider）](/nodes/12/PerpNeg.md) · [PerpNeg引导器](/nodes/12/PerpNegGuider.md) · [EuleCFG++采样器](/nodes/12/SamplerEulerCFGpp.md)

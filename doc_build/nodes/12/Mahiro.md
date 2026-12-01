> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 真寻太可爱了，她应该有个更好的引导功能！！(。・ω・。)（Mahiro）

<div class="node-meta"><code>Mahiro</code><span>experimental</span><span>角色：模型补丁</span></div>

Mahiro 节点修改了引导函数，使其更侧重于正向提示的方向，而非正向与负向提示之间的差异。该节点创建了一个修补后的模型，通过计算归一化条件与非条件去噪输出之间的余弦相似度，应用自定义引导缩放方法。此实验性节点有助于更强烈地将生成结果导向正向提示的预期方向。

## 参数

| 参数      | 类型           | 默认 / 范围 | 说明                                                       |
| ------- | ------------ | ------- | -------------------------------------------------------- |
| `model` | MODEL · 扩散模型 | —（连线输入） | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |

## 输出

| 输出            | 类型    | 说明   |
| ------------- | ----- | ---- |
| patched_model | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![Mahiro 端口与连线示意](/svg/Mahiro.svg)

## 同类节点

[差异扩散DifferentialDiffusion](/nodes/12/DifferentialDiffusion.md) · [保存LoRA](/nodes/12/LoraSave.md) · [SAG自注意力引导](/nodes/12/SelfAttentionGuidance.md) · [Torch编译模型](/nodes/12/TorchCompileModel.md) · [Flux KV 缓存](/nodes/12/FluxKVCache.md) · [FreSca](/nodes/12/FreSca.md) · [混合Latent](/nodes/12/LatentBlend.md) · [Perp-Neg（已弃用，使用PerpNegGuider）](/nodes/12/PerpNeg.md) · [PerpNeg引导器](/nodes/12/PerpNegGuider.md) · [EuleCFG++采样器](/nodes/12/SamplerEulerCFGpp.md)

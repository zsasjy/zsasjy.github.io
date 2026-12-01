> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 采样算法（离散）（ModelSamplingDiscrete）

<div class="node-meta"><code>ModelSamplingDiscrete</code><span>model/patch</span><span>角色：模型补丁</span><span class="star">★ 常用节点</span></div>

此节点旨在通过应用离散采样策略来修改模型的采样行为。它允许选择不同的采样方法，例如 epsilon、v_prediction、lcm 或 x0，并可选择根据零样本噪声比（zsnr）设置调整模型的降噪策略。

## 参数

| 参数         | 类型           | 默认 / 范围                        | 说明                                                       |
| ---------- | ------------ | ------------------------------ | -------------------------------------------------------- |
| `model`    | MODEL · 扩散模型 | —（连线输入）                        | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `sampling` | COMBO        | eps、v_prediction、lcm、x0 …共 6 项 | 由 SamplerCustom 输出的采样封装。                                 |
| `zsnr`     | BOOLEAN · 布尔 | true / false                   | 一个布尔标志，启用时会根据零样本噪声比调整模型的降噪策略。这可能会影响生成样本的质量和特性。           |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`sampling`（eps、v_prediction、lcm、x0 …共 6 项）、`zsnr`（False） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![ModelSamplingDiscrete 端口与连线示意](/svg/ModelSamplingDiscrete.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[采样算法（AuraFlow）](/nodes/01/ModelSamplingAuraFlow.md) · [采样算法（连续EDM）](/nodes/01/ModelSamplingContinuousEDM.md) · [缩放CFG](/nodes/01/RescaleCFG.md) · [模型稀疏注意力](/nodes/01/BlockSparseAttention.md) · [上下文窗口（手动）](/nodes/01/ContextWindowsManual.md) · [LTXV上下文窗口](/nodes/01/LTXVContextWindows.md) · [模型注意力后端](/nodes/01/ModelAttentionBackend.md) · [模型噪声尺度](/nodes/01/ModelNoiseScale.md) · [采样算法（连续V）](/nodes/01/ModelSamplingContinuousV.md) · [RenormCFG](/nodes/01/RenormCFG.md) · [缩放ROPE](/nodes/01/ScaleROPE.md) · [WAN上下文窗口（手动）](/nodes/01/WanContextWindowsManual.md)

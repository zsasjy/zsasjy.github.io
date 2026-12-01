> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 采样算法（连续EDM）（ModelSamplingContinuousEDM）

<div class="node-meta"><code>ModelSamplingContinuousEDM</code><span>model/patch</span><span>角色：模型补丁</span><span class="star">★ 常用节点</span></div>

此节点通过集成连续 EDM（基于能量的扩散模型）采样技术，增强模型的采样能力。它允许在模型采样过程中动态调整噪声水平，从而对生成质量和多样性实现更精细的控制。

## 参数

| 参数          | 类型           | 默认 / 范围                                         | 说明                                                       |
| ----------- | ------------ | ----------------------------------------------- | -------------------------------------------------------- |
| `model`     | MODEL · 扩散模型 | —（连线输入）                                         | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `sampling`  | COMBO        | v_prediction、edm、edm_playground_v2.5、eps …共 5 项 | 由 SamplerCustom 输出的采样封装。                                 |
| `sigma_max` | FLOAT        | 0.0 \~ 1000.0，步长 0.001                          | 高斯模糊的扩散范围，越大越糊。                                          |
| `sigma_min` | FLOAT        | 0.0 \~ 1000.0，步长 0.001                          | 高斯模糊的扩散范围，越大越糊。                                          |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`sampling`（v_prediction、edm、edm_playground_v2.5、eps …共 5 项）、`sigma_max`（120.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![ModelSamplingContinuousEDM 端口与连线示意](/svg/ModelSamplingContinuousEDM.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[采样算法（AuraFlow）](/nodes/01/ModelSamplingAuraFlow.md) · [采样算法（离散）](/nodes/01/ModelSamplingDiscrete.md) · [缩放CFG](/nodes/01/RescaleCFG.md) · [模型稀疏注意力](/nodes/01/BlockSparseAttention.md) · [上下文窗口（手动）](/nodes/01/ContextWindowsManual.md) · [LTXV上下文窗口](/nodes/01/LTXVContextWindows.md) · [模型注意力后端](/nodes/01/ModelAttentionBackend.md) · [模型噪声尺度](/nodes/01/ModelNoiseScale.md) · [采样算法（连续V）](/nodes/01/ModelSamplingContinuousV.md) · [RenormCFG](/nodes/01/RenormCFG.md) · [缩放ROPE](/nodes/01/ScaleROPE.md) · [WAN上下文窗口（手动）](/nodes/01/WanContextWindowsManual.md)

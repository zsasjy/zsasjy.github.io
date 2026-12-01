> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型噪声尺度（ModelNoiseScale）

<div class="node-meta"><code>ModelNoiseScale</code><span>model/patch</span><span>角色：模型补丁</span></div>

此节点用于调整模型采样时使用的噪声缩放。它会创建输入模型的副本，将指定的噪声缩放应用到其采样配置中，并返回修改后的模型。

## 参数

| 参数            | 类型           | 默认 / 范围             | 说明                                              |
| ------------- | ------------ | ------------------- | ----------------------------------------------- |
| `model`       | MODEL · 扩散模型 | —（连线输入）             | 已应用新噪声缩放的修改后的模型。                                |
| `noise_scale` | FLOAT        | 0.0 \~ 64.0，步长 0.01 | 需接入 RandomNoise / DisableNoise 等噪声节点，自定义采样流程必填。 |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`noise_scale`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![ModelNoiseScale 端口与连线示意](/svg/ModelNoiseScale.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[采样算法（AuraFlow）](/nodes/01/ModelSamplingAuraFlow.md) · [采样算法（连续EDM）](/nodes/01/ModelSamplingContinuousEDM.md) · [采样算法（离散）](/nodes/01/ModelSamplingDiscrete.md) · [缩放CFG](/nodes/01/RescaleCFG.md) · [模型稀疏注意力](/nodes/01/BlockSparseAttention.md) · [上下文窗口（手动）](/nodes/01/ContextWindowsManual.md) · [LTXV上下文窗口](/nodes/01/LTXVContextWindows.md) · [模型注意力后端](/nodes/01/ModelAttentionBackend.md) · [采样算法（连续V）](/nodes/01/ModelSamplingContinuousV.md) · [RenormCFG](/nodes/01/RenormCFG.md) · [缩放ROPE](/nodes/01/ScaleROPE.md) · [WAN上下文窗口（手动）](/nodes/01/WanContextWindowsManual.md)

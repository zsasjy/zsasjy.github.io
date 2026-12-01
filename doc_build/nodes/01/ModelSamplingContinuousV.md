> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 采样算法（连续V）（ModelSamplingContinuousV）

<div class="node-meta"><code>ModelSamplingContinuousV</code><span>model/patch</span><span>角色：模型补丁</span></div>

ModelSamplingContinuousV 节点通过应用连续 V-prediction 采样来调整模型的采样行为。它会创建输入模型的克隆，并使用自定义的最小和最大 sigma 值进行配置，以更精细地控制采样过程。

## 参数

| 参数          | 类型           | 默认 / 范围                | 说明                          |
| ----------- | ------------ | ---------------------- | --------------------------- |
| `model`     | MODEL · 扩散模型 | —（连线输入）                | 已应用连续 V-prediction 采样的修改后模型 |
| `sampling`  | COMBO        | v_prediction           | 由 SamplerCustom 输出的采样封装。    |
| `sigma_max` | FLOAT        | 0.0 \~ 1000.0，步长 0.001 | 高斯模糊的扩散范围，越大越糊。             |
| `sigma_min` | FLOAT        | 0.0 \~ 1000.0，步长 0.001 | 高斯模糊的扩散范围，越大越糊。             |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`sampling`（v_prediction）、`sigma_max`（500.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![ModelSamplingContinuousV 端口与连线示意](/svg/ModelSamplingContinuousV.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[采样算法（AuraFlow）](/nodes/01/ModelSamplingAuraFlow.md) · [采样算法（连续EDM）](/nodes/01/ModelSamplingContinuousEDM.md) · [采样算法（离散）](/nodes/01/ModelSamplingDiscrete.md) · [缩放CFG](/nodes/01/RescaleCFG.md) · [模型稀疏注意力](/nodes/01/BlockSparseAttention.md) · [上下文窗口（手动）](/nodes/01/ContextWindowsManual.md) · [LTXV上下文窗口](/nodes/01/LTXVContextWindows.md) · [模型注意力后端](/nodes/01/ModelAttentionBackend.md) · [模型噪声尺度](/nodes/01/ModelNoiseScale.md) · [RenormCFG](/nodes/01/RenormCFG.md) · [缩放ROPE](/nodes/01/ScaleROPE.md) · [WAN上下文窗口（手动）](/nodes/01/WanContextWindowsManual.md)

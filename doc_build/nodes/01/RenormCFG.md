> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# RenormCFG（RenormCFG）

<div class="node-meta"><code>RenormCFG</code><span>model/patch</span><span>角色：模型补丁</span></div>

RenormCFG 节点通过应用条件缩放和归一化来修改扩散模型中的无分类器引导（CFG）过程。它根据指定的时间步阈值和重归一化因子来调整去噪过程，从而在图像生成期间控制条件预测与无条件预测的影响程度。返回的模型将带有这一修补后的 CFG 行为。

## 参数

| 参数           | 类型           | 默认 / 范围              | 说明                                                               |
| ------------ | ------------ | -------------------- | ---------------------------------------------------------------- |
| `model`      | MODEL · 扩散模型 | —（连线输入）              | 应用了重归一化 CFG 函数后的修改模型                                             |
| `cfg_trunc`  | FLOAT        | 0.0 \~ 100.0，步长 0.01 | 应用 CFG 缩放的时间步阈值。当当前时间步低于此值时，会应用 CFG 缩放和重归一化；否则仅使用条件预测（默认值：100.0） |
| `renorm_cfg` | FLOAT        | 0.0 \~ 100.0，步长 0.01 | 重归一化因子，用于限制经 CFG 缩放后的预测相对于原始条件预测的最大范数。值为 0.0 时禁用重归一化（默认值：1.0）    |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`cfg_trunc`（100）、`renorm_cfg`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![RenormCFG 端口与连线示意](/svg/RenormCFG.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[采样算法（AuraFlow）](/nodes/01/ModelSamplingAuraFlow.md) · [采样算法（连续EDM）](/nodes/01/ModelSamplingContinuousEDM.md) · [采样算法（离散）](/nodes/01/ModelSamplingDiscrete.md) · [缩放CFG](/nodes/01/RescaleCFG.md) · [模型稀疏注意力](/nodes/01/BlockSparseAttention.md) · [上下文窗口（手动）](/nodes/01/ContextWindowsManual.md) · [LTXV上下文窗口](/nodes/01/LTXVContextWindows.md) · [模型注意力后端](/nodes/01/ModelAttentionBackend.md) · [模型噪声尺度](/nodes/01/ModelNoiseScale.md) · [采样算法（连续V）](/nodes/01/ModelSamplingContinuousV.md) · [缩放ROPE](/nodes/01/ScaleROPE.md) · [WAN上下文窗口（手动）](/nodes/01/WanContextWindowsManual.md)

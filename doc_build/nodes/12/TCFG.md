> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 切向阻尼CFG（TCFG）

<div class="node-meta"><code>TCFG</code><span>advanced/guidance</span><span>角色：模型补丁</span></div>

TCFG（切向阻尼 CFG）在采样过程中优化无条件（负向）预测，使其更好地与条件（正向）预测对齐。该技术基于研究论文 2503.18137，通过对无条件引导应用切向阻尼来提升输出质量。此节点通过调整无分类器引导过程中无条件预测的处理方式，修改模型的采样行为。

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

![TCFG 端口与连线示意](/svg/TCFG.svg)

## 同类节点

[CFG归一化](/nodes/12/CFGNorm.md) · [CFGZeroStar](/nodes/12/CFGZeroStar.md) · [LTXV 模态引导（音视频耦合）](/nodes/12/LTXVModalityGuidance.md) · [LTXV 时空引导（STG）](/nodes/12/LTXVSpatioTemporalGuidance.md) · [归一化注意力引导](/nodes/12/NAGuidance.md) · [跳过层引导（DiT）](/nodes/12/SkipLayerGuidanceDiT.md) · [跳过层引导（DiT简化）](/nodes/12/SkipLayerGuidanceDiTSimple.md) · [跳过层引导（SD3）](/nodes/12/SkipLayerGuidanceSD3.md)

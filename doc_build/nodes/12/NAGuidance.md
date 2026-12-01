> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 归一化注意力引导（NAGuidance）

<div class="node-meta"><code>NAGuidance</code><span>advanced/guidance</span><span>角色：模型补丁</span></div>

NAGuidance 节点将归一化注意力引导（Normalized Attention Guidance）应用于模型。该技术通过在采样过程中修改模型的注意力机制，使生成结果远离不期望的概念，从而让蒸馏模型或 schnell 模型也能使用负面提示词。

## 参数

| 参数          | 类型           | 默认 / 范围             | 说明                                                       |
| ----------- | ------------ | ------------------- | -------------------------------------------------------- |
| `model`     | MODEL · 扩散模型 | —（连线输入）             | 已启用归一化注意力引导的修补后模型。                                       |
| `nag_scale` | FLOAT        | 0.0 \~ 50.0，步长 0.1  | 引导比例系数。值越高，生成结果越远离负面提示词。（默认值：5.0）                        |
| `nag_alpha` | FLOAT        | 0.0 \~ 1.0，步长 0.01  | 归一化注意力的混合系数。值为 1.0 时完全替换原始注意力，值为 0.0 时则不产生任何影响。（默认值：0.5） |
| `nag_tau`   | FLOAT        | 1.0 \~ 10.0，步长 0.01 | 用于限制归一化比例的缩放系数。（默认值：1.5）                                 |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`nag_scale`（5.0）、`nag_alpha`（0.5） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![NAGuidance 端口与连线示意](/svg/NAGuidance.svg)

## 同类节点

[CFG归一化](/nodes/12/CFGNorm.md) · [CFGZeroStar](/nodes/12/CFGZeroStar.md) · [LTXV 模态引导（音视频耦合）](/nodes/12/LTXVModalityGuidance.md) · [LTXV 时空引导（STG）](/nodes/12/LTXVSpatioTemporalGuidance.md) · [跳过层引导（DiT）](/nodes/12/SkipLayerGuidanceDiT.md) · [跳过层引导（DiT简化）](/nodes/12/SkipLayerGuidanceDiTSimple.md) · [跳过层引导（SD3）](/nodes/12/SkipLayerGuidanceSD3.md) · [切向阻尼CFG](/nodes/12/TCFG.md)

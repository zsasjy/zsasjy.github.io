> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV 模态引导（音视频耦合）（LTXVModalityGuidance）

<div class="node-meta"><code>LTXVModalityGuidance</code><span>advanced/guidance</span><span>角色：模型补丁</span></div>

此节点对 LTXV-AV 模型应用跨模态（音频-视频）引导。在采样过程中，它每一步额外执行一次前向传播，并禁用音频到视频和视频到音频的交叉注意力连接，然后将结果推向耦合预测，以增强音视频同步，例如唇形同步。`modality_scale` 的参考默认值为 3.0；将其设置为 1.0 可禁用额外的前向传播，并且该节点可与 dual-CFG guider 和 STG 协同使用。

## 参数

| 参数               | 类型           | 默认 / 范围             | 说明                                                 |
| ---------------- | ------------ | ------------------- | -------------------------------------------------- |
| `model`          | MODEL · 扩散模型 | —（连线输入）             | 附有 post-CFG 引导函数的克隆模型。此修改后的模型会在采样过程中应用模态引导。        |
| `modality_scale` | FLOAT        | 1.0 \~ 100.0，步长 0.1 | 音视频耦合引导的强度。默认为 3.0。设置为 1.0 可禁用额外的前向传播。             |
| `start_percent`  | FLOAT        | 0.0 \~ 1.0，步长 0.001 | 采样过程中模态引导开始的点，以 0.0 到 1.0 的百分比表示。这是一个高级参数。默认为 0.0。 |
| `end_percent`    | FLOAT        | 0.0 \~ 1.0，步长 0.001 | 采样过程中模态引导结束的点，以 0.0 到 1.0 的百分比表示。这是一个高级参数。默认为 1.0。 |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`modality_scale`（3.0）、`start_percent`（0.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVModalityGuidance 端口与连线示意](/svg/LTXVModalityGuidance.svg)

## 同类节点

[CFG归一化](/nodes/12/CFGNorm.md) · [CFGZeroStar](/nodes/12/CFGZeroStar.md) · [LTXV 时空引导（STG）](/nodes/12/LTXVSpatioTemporalGuidance.md) · [归一化注意力引导](/nodes/12/NAGuidance.md) · [跳过层引导（DiT）](/nodes/12/SkipLayerGuidanceDiT.md) · [跳过层引导（DiT简化）](/nodes/12/SkipLayerGuidanceDiTSimple.md) · [跳过层引导（SD3）](/nodes/12/SkipLayerGuidanceSD3.md) · [切向阻尼CFG](/nodes/12/TCFG.md)

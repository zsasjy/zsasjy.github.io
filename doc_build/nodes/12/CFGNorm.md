> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# CFG归一化（CFGNorm）

<div class="node-meta"><code>CFGNorm</code><span>advanced/guidance</span><span>角色：模型补丁</span></div>

CFGNorm 通过比较条件预测与引导预测的大小（范数），并对结果进行重新缩放，从而调整扩散模型中无分类器引导（CFG）的应用方式。`strength` 值控制调整的应用程度。默认情况下，缩放仅对引导输出进行衰减；而启用 `pre_cfg` 后，会在采样器执行 CFG 合并之前对合并后的噪声进行重新缩放，且不进行钳制，这可能会放大结果。

## 参数

| 参数            | 类型           | 默认 / 范围              | 说明                                                                                                                            |
| ------------- | ------------ | -------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `model`       | MODEL · 扩散模型 | —（连线输入）              | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。                                                                      |
| `strength`    | FLOAT        | 0.0 \~ 100.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。                                                                                                   |
| `pre_cfg`（选填） | BOOLEAN · 布尔 | true / false         | 若为 true，则在采样器的 CFG 合并之前对合并后的噪声进行重新缩放，且不进行钳制（可能会放大结果）。这与 Lens 等模型所使用的范数缩放 CFG 相匹配。默认 false 保持原有的 CFG 之后 x0 空间仅衰减行为。（默认值：False） |

## 输出

| 输出            | 类型    | 说明   |
| ------------- | ----- | ---- |
| patched_model | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`strength`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CFGNorm 端口与连线示意](/svg/CFGNorm.svg)

## 同类节点

[CFGZeroStar](/nodes/12/CFGZeroStar.md) · [LTXV 模态引导（音视频耦合）](/nodes/12/LTXVModalityGuidance.md) · [LTXV 时空引导（STG）](/nodes/12/LTXVSpatioTemporalGuidance.md) · [归一化注意力引导](/nodes/12/NAGuidance.md) · [跳过层引导（DiT）](/nodes/12/SkipLayerGuidanceDiT.md) · [跳过层引导（DiT简化）](/nodes/12/SkipLayerGuidanceDiTSimple.md) · [跳过层引导（SD3）](/nodes/12/SkipLayerGuidanceSD3.md) · [切向阻尼CFG](/nodes/12/TCFG.md)

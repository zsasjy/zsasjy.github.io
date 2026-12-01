> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Latent批处理随机种行为（LatentBatchSeedBehavior）

<div class="node-meta"><code>LatentBatchSeedBehavior</code><span>model/latent/advanced</span><span>角色：潜空间处理</span></div>

LatentBatchSeedBehavior 节点用于修改一批潜在样本的种子行为。它允许在整个批次中随机化或固定种子，从而通过引入变异性或保持生成输出的一致性来影响生成过程。

## 参数

| 参数              | 类型           | 默认 / 范围      | 说明                                      |
| --------------- | ------------ | ------------ | --------------------------------------- |
| `samples`       | LATENT · 潜空间 | —（连线输入）      | LATENT。采样器的输入/输出，需 VAE 解码才能看图。          |
| `seed_behavior` | COMBO        | random、fixed | 决定初始噪声。同种子 + 同参数可完全复现；换种子换构图。上限 2^64-1。 |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples`、`seed_behavior`（fixed） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LatentBatchSeedBehavior 端口与连线示意](/svg/LatentBatchSeedBehavior.svg)

## 同类节点

[Latent相加](/nodes/04/LatentAdd.md) · [Latent插值](/nodes/04/LatentInterpolate.md) · [Latent相乘](/nodes/04/LatentMultiply.md) · [Latent相减](/nodes/04/LatentSubtract.md) · [潜在空间拼接](/nodes/04/LatentConcat.md) · [潜在空间切割](/nodes/04/LatentCut.md) · [Latent切割](/nodes/04/LatentCutToBatch.md)

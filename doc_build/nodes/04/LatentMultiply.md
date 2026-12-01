> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Latent相乘（LatentMultiply）

<div class="node-meta"><code>LatentMultiply</code><span>model/latent/advanced</span><span>角色：潜空间处理</span><span class="star">★ 常用节点</span></div>

LatentMultiply 节点旨在通过指定的乘数缩放样本的潜在表示。此操作允许调整潜在空间内特征的强度或幅度，从而实现对生成内容的微调，或探索给定潜在方向上的变化。

## 参数

| 参数           | 类型           | 默认 / 范围               | 说明                             |
| ------------ | ------------ | --------------------- | ------------------------------ |
| `samples`    | LATENT · 潜空间 | —（连线输入）               | LATENT。采样器的输入/输出，需 VAE 解码才能看图。 |
| `multiplier` | FLOAT        | -10.0 \~ 10.0，步长 0.01 | 倍数放大/缩小系数。                     |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples`、`multiplier`（1.0） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LatentMultiply 端口与连线示意](/svg/LatentMultiply.svg)

## 同类节点

[Latent相加](/nodes/04/LatentAdd.md) · [Latent插值](/nodes/04/LatentInterpolate.md) · [Latent相减](/nodes/04/LatentSubtract.md) · [Latent批处理随机种行为](/nodes/04/LatentBatchSeedBehavior.md) · [潜在空间拼接](/nodes/04/LatentConcat.md) · [潜在空间切割](/nodes/04/LatentCut.md) · [Latent切割](/nodes/04/LatentCutToBatch.md)

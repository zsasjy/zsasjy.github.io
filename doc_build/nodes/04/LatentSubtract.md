> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Latent相减（LatentSubtract）

<div class="node-meta"><code>LatentSubtract</code><span>model/latent/advanced</span><span>角色：潜空间处理</span><span class="star">★ 常用节点</span></div>

LatentSubtract 节点用于从一个潜在表示中减去另一个潜在表示。此操作可通过有效移除一个潜在空间中的特征或属性来操控或修改生成模型的输出特性。

## 参数

| 参数         | 类型           | 默认 / 范围 | 说明          |
| ---------- | ------------ | ------- | ----------- |
| `samples1` | LATENT · 潜空间 | —（连线输入） | 第一路 latent。 |
| `samples2` | LATENT · 潜空间 | —（连线输入） | 第二路 latent。 |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples1`、`samples2` 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LatentSubtract 端口与连线示意](/svg/LatentSubtract.svg)

## 同类节点

[Latent相加](/nodes/04/LatentAdd.md) · [Latent插值](/nodes/04/LatentInterpolate.md) · [Latent相乘](/nodes/04/LatentMultiply.md) · [Latent批处理随机种行为](/nodes/04/LatentBatchSeedBehavior.md) · [潜在空间拼接](/nodes/04/LatentConcat.md) · [潜在空间切割](/nodes/04/LatentCut.md) · [Latent切割](/nodes/04/LatentCutToBatch.md)

> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Latent切割（LatentCutToBatch）

<div class="node-meta"><code>LatentCutToBatch</code><span>model/latent/advanced</span><span>角色：潜空间处理</span></div>

LatentCutToBatch 节点将 latent 表示沿所选维度（时间、宽度或高度）切分为指定大小的切片，并将这些切片堆叠成一个新批次。每个切片成为批次中的独立项，因此 latent 样本的不同部分可以独立处理。

## 参数

| 参数           | 类型           | 默认 / 范围    | 说明                         |
| ------------ | ------------ | ---------- | -------------------------- |
| `samples`    | LATENT · 潜空间 | —（连线输入）    | 生成的 latent 批次，包含已切片并堆叠的样本。 |
| `dim`        | COMBO        | t、x、y      | —                          |
| `slice_size` | INT          | 1 \~ 16384 | —                          |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples`、`dim`（t、x、y）、`slice_size`（1） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LatentCutToBatch 端口与连线示意](/svg/LatentCutToBatch.svg)

## 同类节点

[Latent相加](/nodes/04/LatentAdd.md) · [Latent插值](/nodes/04/LatentInterpolate.md) · [Latent相乘](/nodes/04/LatentMultiply.md) · [Latent相减](/nodes/04/LatentSubtract.md) · [Latent批处理随机种行为](/nodes/04/LatentBatchSeedBehavior.md) · [潜在空间拼接](/nodes/04/LatentConcat.md) · [潜在空间切割](/nodes/04/LatentCut.md)

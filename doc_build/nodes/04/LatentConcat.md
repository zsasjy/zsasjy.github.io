> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 潜在空间拼接（LatentConcat）

<div class="node-meta"><code>LatentConcat</code><span>model/latent/advanced</span><span>角色：潜空间处理</span></div>

The LatentConcat 节点通过沿所选维度将两个潜在样本拼接在一起。它接收两个潜在输入，并沿 x、y 或 t 轴进行拼接，同时可控制哪个样本在前。节点会在执行拼接前自动调整第二个输入的批处理大小，以匹配第一个输入。

## 参数

| 参数         | 类型           | 默认 / 范围          | 说明          |
| ---------- | ------------ | ---------------- | ----------- |
| `samples1` | LATENT · 潜空间 | —（连线输入）          | 第一路 latent。 |
| `samples2` | LATENT · 潜空间 | —（连线输入）          | 第二路 latent。 |
| `dim`      | COMBO        | x、-x、y、-y …共 6 项 | —           |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples1`、`samples2`、`dim`（x、-x、y、-y …共 6 项） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LatentConcat 端口与连线示意](/svg/LatentConcat.svg)

## 同类节点

[Latent相加](/nodes/04/LatentAdd.md) · [Latent插值](/nodes/04/LatentInterpolate.md) · [Latent相乘](/nodes/04/LatentMultiply.md) · [Latent相减](/nodes/04/LatentSubtract.md) · [Latent批处理随机种行为](/nodes/04/LatentBatchSeedBehavior.md) · [潜在空间切割](/nodes/04/LatentCut.md) · [Latent切割](/nodes/04/LatentCutToBatch.md)

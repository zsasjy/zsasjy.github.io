> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Latent应用操作（LatentApplyOperation）

<div class="node-meta"><code>LatentApplyOperation</code><span>model/latent/advanced/operations</span><span>角色：潜空间处理</span></div>

LatentApplyOperation 节点将指定的潜在操作应用于潜在样本。它接收潜在数据和操作作为输入，使用提供的操作处理潜在样本，并返回修改后的潜在数据。此节点允许您在工作流中转换或操作潜在表示。此节点当前标记为实验性。

## 参数

| 参数          | 类型               | 默认 / 范围 | 说明                                     |
| ----------- | ---------------- | ------- | -------------------------------------- |
| `samples`   | LATENT · 潜空间     | —（连线输入） | LATENT。采样器的输入/输出，需 VAE 解码才能看图。         |
| `operation` | LATENT_OPERATION | —（连线输入） | add / subtract / and / or / xor 等布尔运算。 |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples`、`operation` 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LatentApplyOperation 端口与连线示意](/svg/LatentApplyOperation.svg)

## 同类节点

[Latent应用操作CFG](/nodes/04/LatentApplyOperationCFG.md) · [Latent Operation Blend](/nodes/04/LatentOperationBlend.md) · [Latent操作锐化](/nodes/04/LatentOperationSharpen.md) · [Latent操作色调映射Reinhard](/nodes/04/LatentOperationTonemapReinhard.md)

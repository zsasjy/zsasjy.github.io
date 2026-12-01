> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 复制Latent批次（RepeatLatentBatch）

<div class="node-meta"><code>RepeatLatentBatch</code><span>model/latent/batch</span><span>角色：潜空间处理</span><span class="star">★ 常用节点</span></div>

RepeatLatentBatch 节点用于将给定的潜在表示批次按指定次数复制，并可包含噪声掩码和批次索引等附加数据。此功能对于需要同一潜在数据多个实例的操作（如数据增强或特定生成任务）至关重要。

## 参数

| 参数        | 类型           | 默认 / 范围 | 说明                             |
| --------- | ------------ | ------- | ------------------------------ |
| `samples` | LATENT · 潜空间 | —（连线输入） | LATENT。采样器的输入/输出，需 VAE 解码才能看图。 |
| `amount`  | INT          | 1 \~ 64 | 滤镜作用幅度或形态学迭代次数。                |

## 输出

| 输出  | 类型     | 说明  |
| --- | ------ | --- |
| 潜空间 | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples`、`amount`（1） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![RepeatLatentBatch 端口与连线示意](/svg/RepeatLatentBatch.svg)

## 同类节点

[组合Latent批次](/nodes/04/LatentBatch.md) · [从批次获取Latent](/nodes/04/LatentFromBatch.md) · [批量latent](/nodes/04/BatchLatentsNode.md) · [重设Latent批次](/nodes/04/RebatchLatents.md) · [替换视频Latent](/nodes/04/ReplaceVideoLatentFrames.md)

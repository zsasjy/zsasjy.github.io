> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 组合Latent批次（LatentBatch）

<div class="node-meta"><code>LatentBatch</code><span>model/latent/batch</span><span>角色：潜空间处理</span><span class="star">★ 常用节点</span></div>

LatentBatch 节点旨在将两组潜在样本合并为单个批次，在拼接前可能会调整其中一组样本的尺寸以匹配另一组。此操作有助于将不同的潜在表示组合起来，用于后续处理或生成任务。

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

![LatentBatch 端口与连线示意](/svg/LatentBatch.svg)

## 同类节点

[从批次获取Latent](/nodes/04/LatentFromBatch.md) · [复制Latent批次](/nodes/04/RepeatLatentBatch.md) · [批量latent](/nodes/04/BatchLatentsNode.md) · [重设Latent批次](/nodes/04/RebatchLatents.md) · [替换视频Latent](/nodes/04/ReplaceVideoLatentFrames.md)

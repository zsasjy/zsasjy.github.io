> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 合并 SeedVR2 latent（SeedVR2TemporalMerge）

<div class="node-meta"><code>SeedVR2TemporalMerge</code><span>model/latent/seedvr</span><span>角色：潜空间处理</span></div>

此节点将采样的 SeedVR2 潜在时间块重新组合为单个全长潜在变量。指定时间重叠时，它会对每个重叠区域应用汉宁窗交叉淡化，以在块之间创建平滑过渡；重叠为 0 时，则执行简单拼接。

## 参数

| 参数                 | 类型           | 默认 / 范围    | 说明                                                      |
| ------------------ | ------------ | ---------- | ------------------------------------------------------- |
| `latents`          | LATENT · 潜空间 | —（连线输入）    | 按顺序排列的采样时间块。                                            |
| `temporal_overlap` | INT          | 0 \~ 16384 | 分割 SeedVR2 潜在变量的 `temporal_overlap` 输出。0 = 简单拼接。（默认值：0） |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| latent | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `latents`、`temporal_overlap`（0） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SeedVR2TemporalMerge 端口与连线示意](/svg/SeedVR2TemporalMerge.svg)

## 同类节点

[分割 SeedVR2 latent](/nodes/04/SeedVR2TemporalChunk.md)

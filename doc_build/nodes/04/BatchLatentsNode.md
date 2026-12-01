> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 批量latent（BatchLatentsNode）

<div class="node-meta"><code>BatchLatentsNode</code><span>model/latent/batch</span><span>角色：潜空间创建</span></div>

Batch Latents 节点将多个 latent 输入合并为一个批次。它接受可变数量的 latent 样本，并沿批次维度将它们合并，以便后续节点可以一起处理。该节点还会将所有输入的批次索引元数据合并到组合输出中。

## 参数

| 参数        | 类型                | 默认 / 范围 | 说明 |
| --------- | ----------------- | ------- | -- |
| `latents` | COMFY_AUTOGROW_V3 | —（连线输入） | —  |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：—
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `latents` 开始填就能跑起来。输出通常接 `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![BatchLatentsNode 端口与连线示意](/svg/BatchLatentsNode.svg)

## 同类节点

[组合Latent批次](/nodes/04/LatentBatch.md) · [从批次获取Latent](/nodes/04/LatentFromBatch.md) · [复制Latent批次](/nodes/04/RepeatLatentBatch.md) · [重设Latent批次](/nodes/04/RebatchLatents.md) · [替换视频Latent](/nodes/04/ReplaceVideoLatentFrames.md)

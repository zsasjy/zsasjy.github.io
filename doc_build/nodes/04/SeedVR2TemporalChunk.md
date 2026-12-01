> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 分割 SeedVR2 latent（SeedVR2TemporalChunk）

<div class="node-meta"><code>SeedVR2TemporalChunk</code><span>model/latent/seedvr</span><span>角色：潜空间处理</span></div>

此节点将 SeedVR2 视频潜空间变量分割成较小的时序块，以便在可用 VRAM 内逐一处理。它会根据您的 GPU 内存自动计算最佳块大小，或允许您手动指定块大小，并按顺序输出这些块以供处理。

## 参数

| 参数                 | 类型                    | 默认 / 范围    | 说明                                                                         |
| ------------------ | --------------------- | ---------- | -------------------------------------------------------------------------- |
| `latent`           | LATENT · 潜空间          | —（连线输入）    | 要分割的 VAE 编码后的 SeedVR2 潜空间变量。必须是 5 维张量（B, C, T, H, W），且通道数符合 SeedVR2 潜空间预期。 |
| `temporal_overlap` | INT                   | 0 \~ 16384 | 相邻块之间的有效潜空间帧重叠数，用于合并 SeedVR2 潜空间变量。                                        |
| `chunking_mode`    | COMFY_DYNAMICCOMBO_V3 | —（连线输入）    | "manual" 模式精确使用 `frames_per_chunk` 值；"auto" 模式自动预测适合空闲 VRAM 的最大块。          |

## 输出

| 输出               | 类型     | 说明  |
| ---------------- | ------ | --- |
| latents          | LATENT | 潜空间 |
| temporal_overlap | INT    | 整数  |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `latent`、`temporal_overlap`（0）、`chunking_mode` 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SeedVR2TemporalChunk 端口与连线示意](/svg/SeedVR2TemporalChunk.svg)

## 同类节点

[合并 SeedVR2 latent](/nodes/04/SeedVR2TemporalMerge.md)

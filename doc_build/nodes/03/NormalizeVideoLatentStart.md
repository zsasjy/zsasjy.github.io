> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 规格化视频Latent（NormalizeVideoLatentStart）

<div class="node-meta"><code>NormalizeVideoLatentStart</code><span>model/conditioning</span><span>角色：潜空间处理</span></div>

此节点会调整视频 latent 的前几帧，使其看起来更接近后续帧。它从视频中靠后的一组参考帧计算出平均值与变化量，并将这些相同的特征应用到起始帧上。这有助于减小起始帧与视频其余部分之间的差异，从而形成更平滑、更一致的过渡。

## 参数

| 参数                      | 类型           | 默认 / 范围    | 说明                         |
| ----------------------- | ------------ | ---------- | -------------------------- |
| `latent`                | LATENT · 潜空间 | —（连线输入）    | 经过处理的视频 latent，其起始帧已完成归一化。 |
| `start_frame_count`     | INT          | 1 \~ 16384 | 区间起始，可为负。                  |
| `reference_frame_count` | INT          | 1 \~ 16384 | —                          |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| latent | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `latent`、`start_frame_count`（4）、`reference_frame_count`（5） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![NormalizeVideoLatentStart 端口与连线示意](/svg/NormalizeVideoLatentStart.svg)

## 同类节点

[ClipSetLastLayer](/nodes/03/CLIPSetLastLayer.md) · [ClipTextEncode](/nodes/03/CLIPTextEncode.md) · [CLIP视觉编码](/nodes/03/CLIPVisionEncode.md) · [内补模型条件](/nodes/03/InpaintModelConditioning.md) · [参考Latent](/nodes/03/ReferenceLatent.md) · [应用风格模型](/nodes/03/StyleModelApply.md) · [音频编码器编码](/nodes/03/AudioEncoderEncode.md) · [CLIP文本编码(ControlNet)](/nodes/03/CLIPTextEncodeControlnet.md) · [PiD 条件处理](/nodes/03/PiDConditioning.md) · [多参考潜空间](/nodes/03/ReferenceMultiLatent.md) · [ReferenceTimbreAudio](/nodes/03/ReferenceTimbreAudio.md) · [保存条件](/nodes/03/SaveConditioning.md)

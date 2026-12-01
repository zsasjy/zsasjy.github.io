> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 多参考潜空间（ReferenceMultiLatent）

<div class="node-meta"><code>ReferenceMultiLatent</code><span>model/conditioning</span><span>角色：条件修饰</span></div>

一次挂载多张参考图对应的 latent，供多图参考类模型（Kontext/Qwen-Edit）使用。

## 参数

| 参数             | 类型                    | 默认 / 范围 | 说明                          |
| -------------- | --------------------- | ------- | --------------------------- |
| `positive`     | CONDITIONING · 条件     | —（连线输入） | 你希望出现的内容，来自 CLIPTextEncode。 |
| `resolution`   | COMFY_DYNAMICCOMBO_V3 | —（连线输入） | —                           |
| `negative`（选填） | CONDITIONING · 条件     | —（连线输入） | 你不希望出现的内容，CFG>1 时才生效。       |
| `vae`（选填）      | VAE · 自编码器            | —（连线输入） | 潜空间与像素空间的编解码器，必须与主模型同家族。    |
| `images`（选填）   | COMFY_AUTOGROW_V3     | —（连线输入） | IMAGE 张量批次，可一次处理多张。         |

## 输出

| 输出           | 类型           | 说明  |
| ------------ | ------------ | --- |
| positive     | CONDITIONING | 条件  |
| negative     | CONDITIONING | 条件  |
| empty_latent | LATENT       | 潜空间 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`resolution` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ReferenceMultiLatent 端口与连线示意](/svg/ReferenceMultiLatent.svg)

## 同类节点

[ClipSetLastLayer](/nodes/03/CLIPSetLastLayer.md) · [ClipTextEncode](/nodes/03/CLIPTextEncode.md) · [CLIP视觉编码](/nodes/03/CLIPVisionEncode.md) · [内补模型条件](/nodes/03/InpaintModelConditioning.md) · [参考Latent](/nodes/03/ReferenceLatent.md) · [应用风格模型](/nodes/03/StyleModelApply.md) · [音频编码器编码](/nodes/03/AudioEncoderEncode.md) · [CLIP文本编码(ControlNet)](/nodes/03/CLIPTextEncodeControlnet.md) · [规格化视频Latent](/nodes/03/NormalizeVideoLatentStart.md) · [PiD 条件处理](/nodes/03/PiDConditioning.md) · [ReferenceTimbreAudio](/nodes/03/ReferenceTimbreAudio.md) · [保存条件](/nodes/03/SaveConditioning.md)

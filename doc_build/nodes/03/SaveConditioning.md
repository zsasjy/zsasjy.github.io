> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存条件（SaveConditioning）

<div class="node-meta"><code>SaveConditioning</code><span>model/conditioning</span><span>角色：输出落盘</span></div>

此节点将单个 conditioning 保存到输出文件夹中，保存为 safetensors 文件。保存的文件可以移动到 models/embeddings 文件夹，并在之后通过 Load Conditioning 加载，例如用于跳过文本编码器。该节点会将 conditioning 原样传递，因此它之后仍可在工作流中使用。

## 参数

| 参数                | 类型                | 默认 / 范围 | 说明                                                            |
| ----------------- | ----------------- | ------- | ------------------------------------------------------------- |
| `conditioning`    | CONDITIONING · 条件 | —（连线输入） | 传入的同一个 conditioning，未做更改。                                     |
| `filename_prefix` | STRING            | 文本      | 用于构建输出文件名的前缀。文件会写入输出文件夹，并附加一个数字计数器。默认值：`conditioning/ComfyUI` |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| conditioning | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：把 `conditioning` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

属于「输出落盘」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `conditioning`、`filename_prefix`（conditioning/ComfyUI） 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![SaveConditioning 端口与连线示意](/svg/SaveConditioning.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[ClipSetLastLayer](/nodes/03/CLIPSetLastLayer.md) · [ClipTextEncode](/nodes/03/CLIPTextEncode.md) · [CLIP视觉编码](/nodes/03/CLIPVisionEncode.md) · [内补模型条件](/nodes/03/InpaintModelConditioning.md) · [参考Latent](/nodes/03/ReferenceLatent.md) · [应用风格模型](/nodes/03/StyleModelApply.md) · [音频编码器编码](/nodes/03/AudioEncoderEncode.md) · [CLIP文本编码(ControlNet)](/nodes/03/CLIPTextEncodeControlnet.md) · [规格化视频Latent](/nodes/03/NormalizeVideoLatentStart.md) · [PiD 条件处理](/nodes/03/PiDConditioning.md) · [多参考潜空间](/nodes/03/ReferenceMultiLatent.md) · [ReferenceTimbreAudio](/nodes/03/ReferenceTimbreAudio.md)

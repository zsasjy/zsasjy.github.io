> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV 添加潜空间引导（LTXVAddLatentGuide）

<div class="node-meta"><code>LTXVAddLatentGuide</code><span>model/conditioning/ltxv</span><span>角色：条件修饰</span></div>

LTXV Add Latent Guide 节点将已编码的 latent 固定为引导，适用于引导来自较早阶段而非图像的情况。它的效果与 LTXV Add Guide 相同，但无需 VAE 解码/编码往返。空间上小于目标（IC-LoRA 或细节参考）的引导会被扩张到稀疏网格上，其 RoPE 结束位置按相同比例扩展，从而覆盖目标画布，而不是仅处理其左上角。

## 参数

| 参数                   | 类型                | 默认 / 范围            | 说明                                                                                                              |
| -------------------- | ----------------- | ------------------ | --------------------------------------------------------------------------------------------------------------- |
| `positive`           | CONDITIONING · 条件 | —（连线输入）            | 附加了引导的正向条件。                                                                                                     |
| `negative`           | CONDITIONING · 条件 | —（连线输入）            | 附加了引导的负向条件。                                                                                                     |
| `vae`                | VAE · 自编码器        | —（连线输入）            | 用于读取帧放置的降采样索引公式的 VAE 模型。                                                                                        |
| `latent`             | LATENT · 潜空间      | —（连线输入）            | 应用了引导的 latent 输出，包括更新后的 `noise_mask`。                                                                           |
| `guiding_latent`     | LATENT · 潜空间      | —（连线输入）            | 引导 latent。其空间尺寸必须在两个轴上都以相同的整数整除目标的空间尺寸；尺寸相等时按原样固定，尺寸减半时视为 x2 IC-LoRA 参考。                                        |
| `latent_idx`         | INT               | -9999 \~ 9999      | 引导开始的 latent 帧索引，以 latent 帧而非像素帧计数。负值将引导放置在 latent 开始之前的帧上，而不是从其末尾倒数。默认值：0。                                     |
| `strength`           | FLOAT             | 0.0 \~ 1.0，步长 0.01 | 上限为 1.0。扩张后的引导会用负去噪掩码标记其填充位置，以便模型丢弃它们；高于 1.0 时，保留位置也会变为负值，整个引导都会被丢弃。若要超过 1.0 进行放大，请改用 `attention_mask`。默认值：1.0。 |
| `attention_mask`（选填） | MASK · 遮罩         | —（连线输入）            | 可选的像素空间空间掩码。通过自注意力控制逐区域的条件影响，并乘以 `strength`。                                                                    |

## 输出

| 输出       | 类型           | 说明  |
| -------- | ------------ | --- |
| positive | CONDITIONING | 条件  |
| negative | CONDITIONING | 条件  |
| latent   | LATENT       | 潜空间 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`vae` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVAddLatentGuide 端口与连线示意](/svg/LTXVAddLatentGuide.svg)

## 同类节点

[获取 IC-LoRA 参数](/nodes/03/GetICLoRAParameters.md) · [LTXV 添加生成的关键帧](/nodes/03/LTXVAddGeneratedKeyframes.md) · [LTXV添加指导](/nodes/03/LTXVAddGuide.md) · [LTXV条件](/nodes/03/LTXVConditioning.md) · [LTXV裁剪指导](/nodes/03/LTXVCropGuides.md) · [LTXV 时长预测器](/nodes/03/LTXVDurationPredictor.md) · [LTXV 将生成的关键帧转为引导](/nodes/03/LTXVGeneratedKeyframesToGuides.md) · [图像到视频（LTXV）](/nodes/03/LTXVImgToVideo.md) · [LTXV图像转视频（原地）](/nodes/03/LTXVImgToVideoInplace.md) · [LTXV 参考音频（ID-LoRA）](/nodes/03/LTXVReferenceAudio.md) · [LTXV 分离生成的关键帧](/nodes/03/LTXVSeparateGeneratedKeyframes.md)

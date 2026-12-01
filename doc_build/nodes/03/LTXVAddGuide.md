> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV添加指导（LTXVAddGuide）

<div class="node-meta"><code>LTXVAddGuide</code><span>model/conditioning/ltxv</span><span>角色：条件修饰</span></div>

The LTXVAddGuide 节点通过 VAE 编码器对输入图像或视频进行编码，并将它们作为引导关键帧添加到潜空间视频序列中。它更新正向和负向条件，并返回修改后的潜空间，提供设置起始帧、条件强度、可选注意力掩码和可选 IC-LoRA 参数的选项。

## 参数

| 参数                      | 类型                 | 默认 / 范围             | 说明                                                                                                                                                    |
| ----------------------- | ------------------ | ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| `positive`              | CONDITIONING · 条件  | —（连线输入）             | 已更新关键帧引导信息的正向条件。                                                                                                                                      |
| `negative`              | CONDITIONING · 条件  | —（连线输入）             | 已更新关键帧引导信息的负向条件。                                                                                                                                      |
| `vae`                   | VAE · 自编码器         | —（连线输入）             | 用于编码输入图像/视频帧的 VAE 模型。                                                                                                                                 |
| `latent`                | LATENT · 潜空间       | —（连线输入）             | 已纳入条件化帧并更新噪声掩码的潜空间序列。                                                                                                                                 |
| `image`                 | IMAGE · 图像         | —（连线输入）             | RGB 图像输入；尺寸不一致会被缩放或裁切。                                                                                                                                |
| `frame_idx`             | INT                | -9999 \~ 9999       | —                                                                                                                                                     |
| `strength`              | FLOAT              | 0.0 \~ 10.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。                                                                                                                           |
| `attention_mask`（选填）    | MASK · 遮罩          | —（连线输入）             | 可选的像素空间空间掩码。通过自注意力控制逐区域的条件影响，并乘以 `strength`。                                                                                                          |
| `iclora_parameters`（选填） | IC_LORA_PARAMETERS | —（连线输入）             | 可选的 IC-LoRA 参数，来自 Get IC-LoRA Parameters 节点。用于根据某些 IC-LoRA（例如 `reference_downscale_factor` > 1 的 IC-LoRA）的要求调整引导处理。当链式连接时，每个 LTXVAddGuide 仅使用连接到它的参数。 |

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

![LTXVAddGuide 端口与连线示意](/svg/LTXVAddGuide.svg)

## 同类节点

[获取 IC-LoRA 参数](/nodes/03/GetICLoRAParameters.md) · [LTXV 添加生成的关键帧](/nodes/03/LTXVAddGeneratedKeyframes.md) · [LTXV 添加潜空间引导](/nodes/03/LTXVAddLatentGuide.md) · [LTXV条件](/nodes/03/LTXVConditioning.md) · [LTXV裁剪指导](/nodes/03/LTXVCropGuides.md) · [LTXV 时长预测器](/nodes/03/LTXVDurationPredictor.md) · [LTXV 将生成的关键帧转为引导](/nodes/03/LTXVGeneratedKeyframesToGuides.md) · [图像到视频（LTXV）](/nodes/03/LTXVImgToVideo.md) · [LTXV图像转视频（原地）](/nodes/03/LTXVImgToVideoInplace.md) · [LTXV 参考音频（ID-LoRA）](/nodes/03/LTXVReferenceAudio.md) · [LTXV 分离生成的关键帧](/nodes/03/LTXVSeparateGeneratedKeyframes.md)

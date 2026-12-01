> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV 将生成的关键帧转为引导（LTXVGeneratedKeyframesToGuides）

<div class="node-meta"><code>LTXVGeneratedKeyframesToGuides</code><span>model/conditioning/ltxv</span><span>角色：条件修饰</span></div>

LTXV Generated Keyframes to Guides 节点将来自较早阶段生成的关键帧固定为后续画布上的冻结图像引导。它会将关键帧解码为独立帧，必要时调整其大小，并以噪声掩码 0 写入它们，使其不会再次被去噪。在时间上采样后，记录的索引会从生成它们所在的画布缩放到当前画布；使用 `override_frame_indices` 可显式设置位置。

- - `keyframes` 输入必须连接到 LTXV Separate Generated Keyframes 的 `keyframes` 输出。如果 latent 不携带生成的关键帧位置，节点会报错。
- - `positive` 和 `negative` 条件输入必须来自 LTXV Separate Generated Keyframes 的 positive 和 negative 输出。如果正向条件仍携带生成的关键帧，节点会报错。
- - `latent` 输入必须是普通视频 latent（5D 张量）。必须在使用 Concat AV Latent 合并视频和音频 latent 之前添加引导。
- - 仅支持批次大小为 1。每个引导都从一个图像编码而来，因此它不能在不同批次元素之间有所差异。

## 参数

| 参数                           | 类型                | 默认 / 范围             | 说明                                                                                        |
| ---------------------------- | ----------------- | ------------------- | ----------------------------------------------------------------------------------------- |
| `positive`                   | CONDITIONING · 条件 | —（连线输入）             | 将关键帧固定为图像引导的正向条件。                                                                         |
| `negative`                   | CONDITIONING · 条件 | —（连线输入）             | 将关键帧固定为图像引导的负向条件。                                                                         |
| `vae`                        | VAE · 自编码器        | —（连线输入）             | 如果需要调整大小，用于解码关键帧的 VAE。                                                                    |
| `latent`                     | LATENT · 潜空间      | —（连线输入）             | 将关键帧添加为冻结引导的目标视频 latent。                                                                  |
| `keyframes`                  | LATENT · 潜空间      | —（连线输入）             | —                                                                                         |
| `strength`                   | FLOAT             | 0.0 \~ 10.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。                                                               |
| `override_frame_indices`（选填） | STRING            | 文本                  | 可选 — 固定到这些像素帧，而不是记录的（或自动缩放的）位置。为每个关键帧提供一个索引。留空以复用记录的位置，或当目标画布长度不同时（例如时间 x2 后）缩放它们。（默认：""） |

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

![LTXVGeneratedKeyframesToGuides 端口与连线示意](/svg/LTXVGeneratedKeyframesToGuides.svg)

## 同类节点

[获取 IC-LoRA 参数](/nodes/03/GetICLoRAParameters.md) · [LTXV 添加生成的关键帧](/nodes/03/LTXVAddGeneratedKeyframes.md) · [LTXV添加指导](/nodes/03/LTXVAddGuide.md) · [LTXV 添加潜空间引导](/nodes/03/LTXVAddLatentGuide.md) · [LTXV条件](/nodes/03/LTXVConditioning.md) · [LTXV裁剪指导](/nodes/03/LTXVCropGuides.md) · [LTXV 时长预测器](/nodes/03/LTXVDurationPredictor.md) · [图像到视频（LTXV）](/nodes/03/LTXVImgToVideo.md) · [LTXV图像转视频（原地）](/nodes/03/LTXVImgToVideoInplace.md) · [LTXV 参考音频（ID-LoRA）](/nodes/03/LTXVReferenceAudio.md) · [LTXV 分离生成的关键帧](/nodes/03/LTXVSeparateGeneratedKeyframes.md)

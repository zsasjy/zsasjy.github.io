> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV 添加生成的关键帧（LTXVAddGeneratedKeyframes）

<div class="node-meta"><code>LTXVAddGeneratedKeyframes</code><span>model/conditioning/ltxv</span><span>角色：条件修饰</span></div>

LTXV Add Generated Keyframes 节点将细节关键帧追加到视频 latent。每个关键帧是一个由 token 组成的 latent 帧，位于单个像素帧之上；它会与视频一起被去噪，并且不属于解码输出的一部分。放置方式为每隔 `interval_frames` 个像素一个槽位，跳过 I2V 帧、现有引导，以及已经附加在条件上的生成关键帧；可使用 LTXV Separate Generated Keyframes 将它们取出。需要一个针对生成关键帧训练的 checkpoint（即带有 `keyframes_abs_pos_embedding` 的 checkpoint）。

- - `interval_frames` 参数设置自动放置关键帧的间距。值越高，关键帧越少且间距越宽；值越低，生成的关键帧越多。
- - `keyframes` 输入允许你使用现有 keyframes 或视频 latent 初始化新关键帧。如果提供的是较长的普通视频 latent，则会在每个新槽位复制最近的视频帧。这些关键帧仍会被去噪，不会作为引导固定。
- - `frame_indices` 参数允许你指定关键帧应放置的确切像素帧索引。提供后，`interval_frames` 会被忽略。该列表必须包含有效像素范围内的唯一整数，且不允许第 0 帧。
- - `positive` 和 `negative` 输出包含附加了生成关键帧注意力的条件。

## 参数

| 参数                    | 类型                | 默认 / 范围   | 说明                                                                                                                                                                                     |
| --------------------- | ----------------- | --------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `positive`            | CONDITIONING · 条件 | —（连线输入）   | 附加了生成关键帧注意力的正向条件。                                                                                                                                                                      |
| `negative`            | CONDITIONING · 条件 | —（连线输入）   | 附加了生成关键帧注意力的负向条件。                                                                                                                                                                      |
| `vae`                 | VAE · 自编码器        | —（连线输入）   | 仅用于读取 latent 缩放因子。                                                                                                                                                                     |
| `latent`              | LATENT · 潜空间      | —（连线输入）   | 在 T 上追加了生成关键帧的视频 latent。                                                                                                                                                               |
| `interval_frames`（选填） | INT               | 1 \~ 1024 | 自动放置的像素帧步长。默认 24 在 24 fps 下约为每秒一个关键帧。已占用的像素会被跳过。设置 `frame_indices` 时忽略。（默认：24）                                                                                                         |
| `keyframes`（选填）       | LATENT · 潜空间      | —（连线输入）   | 用于初始化新关键帧的可选内容。连接来自较早 Separate 的关键帧（相同空间尺寸），或连接一个普通视频 latent，以在每个新槽位复制最近的帧（例如在时序放大之后）。这些内容仍会被去噪，而不会作为引导固定。除非设置了 `frame_indices`，否则会忽略 keyframes latent 上记录的索引。仅当采样从低于 sigma 1 开始时才会生效。 |
| `frame_indices`（选填）   | STRING            | 文本        | 可选的像素帧索引。留空时，根据当前画布上的 `interval_frames` 进行放置。设置后，此列表即为放置位置（连接的 keyframes 按顺序匹配）。允许最后一帧；不允许第 0 帧（它已经是独立 token）。（默认：空字符串）                                                                |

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

![LTXVAddGeneratedKeyframes 端口与连线示意](/svg/LTXVAddGeneratedKeyframes.svg)

## 同类节点

[获取 IC-LoRA 参数](/nodes/03/GetICLoRAParameters.md) · [LTXV添加指导](/nodes/03/LTXVAddGuide.md) · [LTXV 添加潜空间引导](/nodes/03/LTXVAddLatentGuide.md) · [LTXV条件](/nodes/03/LTXVConditioning.md) · [LTXV裁剪指导](/nodes/03/LTXVCropGuides.md) · [LTXV 时长预测器](/nodes/03/LTXVDurationPredictor.md) · [LTXV 将生成的关键帧转为引导](/nodes/03/LTXVGeneratedKeyframesToGuides.md) · [图像到视频（LTXV）](/nodes/03/LTXVImgToVideo.md) · [LTXV图像转视频（原地）](/nodes/03/LTXVImgToVideoInplace.md) · [LTXV 参考音频（ID-LoRA）](/nodes/03/LTXVReferenceAudio.md) · [LTXV 分离生成的关键帧](/nodes/03/LTXVSeparateGeneratedKeyframes.md)

> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV 分离生成的关键帧（LTXVSeparateGeneratedKeyframes）

<div class="node-meta"><code>LTXVSeparateGeneratedKeyframes</code><span>model/conditioning/ltxv</span><span>角色：条件修饰</span></div>

LTXV Separate Generated Keyframes 节点将 LTXV Add Generated Keyframes 添加的生成关键帧从采样后的 latent 中分离出来，并将它们从 conditioning 中移除。请在空间放大视频 latent 之前使用它。不要先运行 LTXV Crop Guides —— 它会把生成关键帧视为可丢弃的引导并丢弃它们。

- - `keyframes_to_batch` 参数决定关键帧是作为单帧 latent 的批次返回，还是作为一个多帧 latent 返回。
- - 该节点确保在进行任何进一步处理之前，从 conditioning 和 latent 中移除生成关键帧。
- - `keyframes` 输出可用于为生成关键帧初始化新槽位，或将它们固定为冻结的图像引导。
- - 如果 latent 不包含生成关键帧，或关键帧与预期格式不匹配，该节点会抛出 `ValueError`。

## 参数

| 参数                   | 类型                | 默认 / 范围      | 说明                                                                                               |
| -------------------- | ----------------- | ------------ | ------------------------------------------------------------------------------------------------ |
| `positive`           | CONDITIONING · 条件 | —（连线输入）      | 已移除生成关键帧元数据的正向 conditioning。                                                                     |
| `negative`           | CONDITIONING · 条件 | —（连线输入）      | 已移除生成关键帧元数据的负向 conditioning。                                                                     |
| `latent`             | LATENT · 潜空间      | —（连线输入）      | 已剥离生成关键帧的视频 latent。                                                                              |
| `keyframes_to_batch` | BOOLEAN · 布尔      | true / false | 将关键帧作为单帧 latent 的批次返回。关闭此选项可将其作为一个多帧 latent 返回，这正是 latent 上采样器和后续的 Add Generated Keyframes 所期望的。 |

## 输出

| 输出        | 类型           | 说明  |
| --------- | ------------ | --- |
| positive  | CONDITIONING | 条件  |
| negative  | CONDITIONING | 条件  |
| latent    | LATENT       | 潜空间 |
| keyframes | LATENT       | 潜空间 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`latent` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVSeparateGeneratedKeyframes 端口与连线示意](/svg/LTXVSeparateGeneratedKeyframes.svg)

## 同类节点

[获取 IC-LoRA 参数](/nodes/03/GetICLoRAParameters.md) · [LTXV 添加生成的关键帧](/nodes/03/LTXVAddGeneratedKeyframes.md) · [LTXV添加指导](/nodes/03/LTXVAddGuide.md) · [LTXV 添加潜空间引导](/nodes/03/LTXVAddLatentGuide.md) · [LTXV条件](/nodes/03/LTXVConditioning.md) · [LTXV裁剪指导](/nodes/03/LTXVCropGuides.md) · [LTXV 时长预测器](/nodes/03/LTXVDurationPredictor.md) · [LTXV 将生成的关键帧转为引导](/nodes/03/LTXVGeneratedKeyframesToGuides.md) · [图像到视频（LTXV）](/nodes/03/LTXVImgToVideo.md) · [LTXV图像转视频（原地）](/nodes/03/LTXVImgToVideoInplace.md) · [LTXV 参考音频（ID-LoRA）](/nodes/03/LTXVReferenceAudio.md)

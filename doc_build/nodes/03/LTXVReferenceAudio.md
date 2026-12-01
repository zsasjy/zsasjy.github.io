> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV 参考音频（ID-LoRA）（LTXVReferenceAudio）

<div class="node-meta"><code>LTXVReferenceAudio</code><span>model/conditioning/ltxv</span><span>角色：模型补丁</span></div>

LTXV Reference Audio 将说话人的语音身份从参考音频片段迁移到生成的音频中。它将参考音频编码到条件化数据中，并可选地通过身份引导来修补模型，该引导会在每一步执行一次不包含参考音频的额外前向传递，以增强说话人身份效果。

## 参数

| 参数                        | 类型                | 默认 / 范围              | 说明                                                                    |
| ------------------------- | ----------------- | -------------------- | --------------------------------------------------------------------- |
| `model`                   | MODEL · 扩散模型      | —（连线输入）              | 已使用身份引导函数修补的模型。                                                       |
| `positive`                | CONDITIONING · 条件 | —（连线输入）              | 正向条件化数据，现在包含编码后的参考音频数据。                                               |
| `negative`                | CONDITIONING · 条件 | —（连线输入）              | 负向条件化数据，现在包含编码后的参考音频数据。                                               |
| `reference_audio`         | AUDIO · 音频        | —（连线输入）              | 要迁移其说话人身份的参考音频片段。建议约 5 秒（训练时长）。过短或过长的片段可能会降低语音身份迁移效果。                 |
| `audio_vae`               | VAE · 自编码器        | —（连线输入）              | 用于编码的 LTXV Audio VAE。                                                 |
| `identity_guidance_scale` | FLOAT             | 0.0 \~ 100.0，步长 0.01 | 身份引导的强度。每一步都会执行一次不包含参考音频的额外前向传递，以增强说话人身份。设置为 0 可禁用（不执行额外传递）。（默认值：3.0） |
| `start_percent`           | FLOAT             | 0.0 \~ 1.0，步长 0.001  | 身份引导生效的 sigma 范围的起始值。（默认值：0.0）                                        |
| `end_percent`             | FLOAT             | 0.0 \~ 1.0，步长 0.001  | 身份引导生效的 sigma 范围的结束值。（默认值：1.0）                                        |

## 输出

| 输出       | 类型           | 说明   |
| -------- | ------------ | ---- |
| MODEL    | MODEL        | 扩散模型 |
| positive | CONDITIONING | 条件   |
| negative | CONDITIONING | 条件   |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`positive`、`negative` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVReferenceAudio 端口与连线示意](/svg/LTXVReferenceAudio.svg)

## 同类节点

[获取 IC-LoRA 参数](/nodes/03/GetICLoRAParameters.md) · [LTXV 添加生成的关键帧](/nodes/03/LTXVAddGeneratedKeyframes.md) · [LTXV添加指导](/nodes/03/LTXVAddGuide.md) · [LTXV 添加潜空间引导](/nodes/03/LTXVAddLatentGuide.md) · [LTXV条件](/nodes/03/LTXVConditioning.md) · [LTXV裁剪指导](/nodes/03/LTXVCropGuides.md) · [LTXV 时长预测器](/nodes/03/LTXVDurationPredictor.md) · [LTXV 将生成的关键帧转为引导](/nodes/03/LTXVGeneratedKeyframesToGuides.md) · [图像到视频（LTXV）](/nodes/03/LTXVImgToVideo.md) · [LTXV图像转视频（原地）](/nodes/03/LTXVImgToVideoInplace.md) · [LTXV 分离生成的关键帧](/nodes/03/LTXVSeparateGeneratedKeyframes.md)

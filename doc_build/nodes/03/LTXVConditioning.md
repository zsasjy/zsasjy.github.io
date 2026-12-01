> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV条件（LTXVConditioning）

<div class="node-meta"><code>LTXVConditioning</code><span>model/conditioning/ltxv</span><span>角色：条件修饰</span></div>

LTXVConditioning 节点为视频生成模型的正向和负向 conditioning 输入添加帧率信息。它接收已有的 conditioning 数据，并将指定的帧率值应用于两个 conditioning 集合，使其适用于视频模型处理。

## 参数

| 参数           | 类型                | 默认 / 范围               | 说明                          |
| ------------ | ----------------- | --------------------- | --------------------------- |
| `positive`   | CONDITIONING · 条件 | —（连线输入）               | 你希望出现的内容，来自 CLIPTextEncode。 |
| `negative`   | CONDITIONING · 条件 | —（连线输入）               | 你不希望出现的内容，CFG>1 时才生效。       |
| `frame_rate` | FLOAT             | 0.0 \~ 1000.0，步长 0.01 | 编码时的每秒帧数。                   |

## 输出

| 输出       | 类型           | 说明 |
| -------- | ------------ | -- |
| positive | CONDITIONING | 条件 |
| negative | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`frame_rate`（25.0） 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVConditioning 端口与连线示意](/svg/LTXVConditioning.svg)

## 同类节点

[获取 IC-LoRA 参数](/nodes/03/GetICLoRAParameters.md) · [LTXV 添加生成的关键帧](/nodes/03/LTXVAddGeneratedKeyframes.md) · [LTXV添加指导](/nodes/03/LTXVAddGuide.md) · [LTXV 添加潜空间引导](/nodes/03/LTXVAddLatentGuide.md) · [LTXV裁剪指导](/nodes/03/LTXVCropGuides.md) · [LTXV 时长预测器](/nodes/03/LTXVDurationPredictor.md) · [LTXV 将生成的关键帧转为引导](/nodes/03/LTXVGeneratedKeyframesToGuides.md) · [图像到视频（LTXV）](/nodes/03/LTXVImgToVideo.md) · [LTXV图像转视频（原地）](/nodes/03/LTXVImgToVideoInplace.md) · [LTXV 参考音频（ID-LoRA）](/nodes/03/LTXVReferenceAudio.md) · [LTXV 分离生成的关键帧](/nodes/03/LTXVSeparateGeneratedKeyframes.md)

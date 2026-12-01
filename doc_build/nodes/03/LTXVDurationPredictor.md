> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV 时长预测器（LTXVDurationPredictor）

<div class="node-meta"><code>LTXVDurationPredictor</code><span>model/conditioning/ltxv</span><span>角色：数值读取</span></div>

此节点使用由 `ModelPatchLoader` 加载的 LTX 2.4 duration head，根据文本提示预测自然镜头时长，然后将结果对齐到 VAE 的 8k+1 帧网格。该预测会根据所选帧率以及最小和最大时长限制转换为帧数。

## 参数

| 参数              | 类型                | 默认 / 范围              | 说明                                                                     |
| --------------- | ----------------- | -------------------- | ---------------------------------------------------------------------- |
| `model`         | MODEL · 扩散模型      | —（连线输入）              | 用于预处理文本嵌入并运行 duration head 的模型。                                        |
| `positive`      | CONDITIONING · 条件 | —（连线输入）              | 为时长预测提供提示词的文本嵌入和元数据的 conditioning。                                     |
| `duration_head` | MODEL_PATCH       | —（连线输入）              | 通过 `ModelPatchLoader` 加载的 LTX 2.4 duration head。必须是 LTX duration head。 |
| `frame_rate`    | FLOAT             | 1.0 \~ 120.0，步长 0.01 | 帧速率（每秒帧数），用于将秒转换为帧（默认值：24.0）。                                          |
| `min_seconds`   | FLOAT             | 0.5 \~ 120.0，步长 0.1  | 将预测转换为帧数时的最小时长（秒）（默认值：1.0）。                                            |
| `max_seconds`   | FLOAT             | 0.5 \~ 120.0，步长 0.1  | 将预测转换为帧数时的最大时长（秒）（默认值：20.0）。                                           |

## 输出

| 输出         | 类型    | 说明 |
| ---------- | ----- | -- |
| num_frames | INT   | 整数 |
| seconds    | FLOAT | 浮点 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `model`、`positive`、`duration_head` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `任何 INT 参数口`。输出类型是 INT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVDurationPredictor 端口与连线示意](/svg/LTXVDurationPredictor.svg)

## 同类节点

[获取 IC-LoRA 参数](/nodes/03/GetICLoRAParameters.md) · [LTXV 添加生成的关键帧](/nodes/03/LTXVAddGeneratedKeyframes.md) · [LTXV添加指导](/nodes/03/LTXVAddGuide.md) · [LTXV 添加潜空间引导](/nodes/03/LTXVAddLatentGuide.md) · [LTXV条件](/nodes/03/LTXVConditioning.md) · [LTXV裁剪指导](/nodes/03/LTXVCropGuides.md) · [LTXV 将生成的关键帧转为引导](/nodes/03/LTXVGeneratedKeyframesToGuides.md) · [图像到视频（LTXV）](/nodes/03/LTXVImgToVideo.md) · [LTXV图像转视频（原地）](/nodes/03/LTXVImgToVideoInplace.md) · [LTXV 参考音频（ID-LoRA）](/nodes/03/LTXVReferenceAudio.md) · [LTXV 分离生成的关键帧](/nodes/03/LTXVSeparateGeneratedKeyframes.md)

> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 获取 IC-LoRA 参数（GetICLoRAParameters）

<div class="node-meta"><code>GetICLoRAParameters</code><span>model/conditioning/ltxv</span><span>角色：功能节点</span></div>

此节点从加载了 LoRA 的模型中读取元数据，以提取 IC-LoRA 参数，例如参考下采样因子（`reference_downscale_factor`）。当 LoRA 需要对引导进行特殊处理时，它将这些参数作为结构化对象输出，可连接到 LTXVAddGuide 节点。

## 参数

| 参数             | 类型           | 默认 / 范围 | 说明                                   |
| -------------- | ------------ | ------- | ------------------------------------ |
| `iclora_model` | MODEL · 扩散模型 | —（连线输入） | 从 LoRA 加载器直接输出的特定 IC-LoRA，用于从中提取元数据。 |

## 输出

| 输出                | 类型                 | 说明                 |
| ----------------- | ------------------ | ------------------ |
| iclora_parameters | IC_LORA_PARAMETERS | IC_LORA_PARAMETERS |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：同类型下游
- **接线**：上游由 CheckpointLoaderSimple / UNETLoader 提供 `iclora_model`，输出 `iclora_parameters`（IC_LORA_PARAMETERS） 交给 同类型下游。

## 使用案例

从 `iclora_model` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `同类型下游`。输出类型是 IC_LORA_PARAMETERS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![GetICLoRAParameters 端口与连线示意](/svg/GetICLoRAParameters.svg)

## 同类节点

[LTXV 添加生成的关键帧](/nodes/03/LTXVAddGeneratedKeyframes.md) · [LTXV添加指导](/nodes/03/LTXVAddGuide.md) · [LTXV 添加潜空间引导](/nodes/03/LTXVAddLatentGuide.md) · [LTXV条件](/nodes/03/LTXVConditioning.md) · [LTXV裁剪指导](/nodes/03/LTXVCropGuides.md) · [LTXV 时长预测器](/nodes/03/LTXVDurationPredictor.md) · [LTXV 将生成的关键帧转为引导](/nodes/03/LTXVGeneratedKeyframesToGuides.md) · [图像到视频（LTXV）](/nodes/03/LTXVImgToVideo.md) · [LTXV图像转视频（原地）](/nodes/03/LTXVImgToVideoInplace.md) · [LTXV 参考音频（ID-LoRA）](/nodes/03/LTXVReferenceAudio.md) · [LTXV 分离生成的关键帧](/nodes/03/LTXVSeparateGeneratedKeyframes.md)

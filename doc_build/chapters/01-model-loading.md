> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 01 模型加载与合并

加载器决定「用什么画」，补丁决定「怎么画」。这一章覆盖权重读取（整合包 / UNet / CLIP / VAE / LoRA / ControlNet）、模型增强补丁（采样偏移、FreeU、分块注意力）以及模型合并与训练。读这一章要记住一件事：**家族必须一致** —— SD1.5 的 LoRA 挂到 SDXL 上不会报错，但结果一定是糊的。

## 关联工作流

### 文生图最小链路

![文生图最小链路](/svg/wf-txt2img.svg)

<p class="figcap">任何 ComfyUI 工作流都逃不开这四段：加载模型 → 编码提示词 + 建空白潜空间 → 采样 → 解码落盘。先把这个骨架跑通，再往上加节点。</p>

### LoRA 叠加与提示词控制

![LoRA 叠加与提示词控制](/svg/wf-lora.svg)

<p class="figcap">LoRA 接在模型与 CLIP 之间，可以多级串联；提示词侧用 CLIPTextEncode 的权重语法与 ConditioningCombine 做分区/叠加。模型强度与 CLIP 强度分开调，是控制「像不像」的关键。</p>

## 本章节点分布

| 分类                             | 中文名                     | 节点数 |
| ------------------------------ | ----------------------- | --- |
| `model/loaders`                | 模型加载器                   | 38  |
| `model/merging/model specific` | 模型合并 · 专用结构             | 16  |
| `model/patch`                  | 模型补丁                    | 14  |
| `model/merging`                | 模型合并                    | 13  |
| `model/patch/unet`             | 模型补丁 · UNet 增强          | 8   |
| `model/training`               | 模型训练                    | 6   |
| `model/patch/flux`             | 模型补丁 · Flux             | 2   |
| `model/patch/minimax`          | 模型补丁 · MiniMax          | 2   |
| `model/patch/anima`            | 模型补丁 · Anima            | 1   |
| `model/patch/chroma radiance`  | 模型补丁 · Chroma Radiance  | 1   |
| `model/patch/hidream`          | 模型补丁 · HiDream          | 1   |
| `model/patch/ltxv`             | 模型补丁 · LTXV             | 1   |
| `model/patch/qwen`             | 模型补丁 · Qwen-Image       | 1   |
| `model/patch/sensenova`        | 模型补丁 · SenseNova        | 1   |
| `model/patch/stable cascade`   | 模型补丁 · Stable Cascade   | 1   |
| `model/patch/stable diffusion` | 模型补丁 · Stable Diffusion | 1   |
| `model/patch/supir`            | 模型补丁 · SUPIR            | 1   |
| `model/patch/wan`              | 模型补丁 · Wan              | 1   |

## 节点清单

### 模型加载器

<span class="catpath">`model/loaders` · 38 个</span>

| 节点                                                                                                          | 角色            | 参数 | 输出                               |
| ----------------------------------------------------------------------------------------------------------- | ------------- | -- | -------------------------------- |
| [加载音频编码器](/nodes/01/AudioEncoderLoader.md)<br/><code>AudioEncoderLoader</code>                              | 功能节点          | 1  | AUDIO_ENCODER                    |
| [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) ★<br/><code>CheckpointLoader</code>                     | 模型加载          | 2  | MODEL / CLIP / VAE               |
| [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) ★<br/><code>CheckpointLoaderSimple</code>          | 模型加载          | 1  | MODEL / CLIP / VAE               |
| [ClipLoader](/nodes/01/CLIPLoader.md) ★<br/><code>CLIPLoader</code>                                         | 文本编码器加载       | 3  | CLIP                             |
| [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) ★<br/><code>CLIPVisionLoader</code>                               | 视觉编码器加载       | 1  | CLIP_VISION                      |
| [加载条件](/nodes/01/ConditioningLoader.md)<br/><code>ConditioningLoader</code>                                 | 条件编码          | 1  | CONDITIONING                     |
| [加载ControlNet模型](/nodes/01/ControlNetLoader.md) ★<br/><code>ControlNetLoader</code>                         | ControlNet 加载 | 1  | CONTROL_NET                      |
| [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) ★<br/><code>DiffControlNetLoader</code>           | ControlNet 加载 | 2  | CONTROL_NET                      |
| [Diffusers加载器](/nodes/01/DiffusersLoader.md) ★<br/><code>DiffusersLoader</code>                             | 模型加载          | 1  | MODEL / CLIP / VAE               |
| [双CLIP加载器](/nodes/01/DualCLIPLoader.md) ★<br/><code>DualCLIPLoader</code>                                   | 文本编码器加载       | 4  | CLIP                             |
| [加载帧插值模型](/nodes/01/FrameInterpolationModelLoader.md)<br/><code>FrameInterpolationModelLoader</code>        | 功能节点          | 1  | INTERP_MODEL                     |
| [GLIGEN加载器](/nodes/01/GLIGENLoader.md)<br/><code>GLIGENLoader</code>                                        | 功能节点          | 1  | GLIGEN                           |
| [超网络加载器](/nodes/01/HypernetworkLoader.md) ★<br/><code>HypernetworkLoader</code>                             | 模型补丁          | 3  | MODEL                            |
| [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) ★<br/><code>ImageOnlyCheckpointLoader</code>   | 模型加载          | 1  | MODEL / CLIP_VISION / VAE        |
| [加载Latent放大模型](/nodes/01/LatentUpscaleModelLoader.md)<br/><code>LatentUpscaleModelLoader</code>             | 功能节点          | 1  | LATENT_UPSCALE_MODEL             |
| [加载背景移除模型](/nodes/01/LoadBackgroundRemovalModel.md)<br/><code>LoadBackgroundRemovalModel</code>             | 功能节点          | 1  | BACKGROUND_REMOVAL               |
| [Load Depth Anything 3](/nodes/01/LoadDA3Model.md)<br/><code>LoadDA3Model</code>                            | 功能节点          | 2  | DA3_MODEL                        |
| [Load LoRA (Model)](/nodes/01/LoadLoraModel.md)<br/><code>LoadLoraModel</code>                              | 模型补丁          | 2  | MODEL                            |
| [Load LoRA (Text Encoder)](/nodes/01/LoadLoraTextEncoder.md)<br/><code>LoadLoraTextEncoder</code>           | CLIP 处理       | 2  | CLIP                             |
| [加载 MediaPipe 人脸标记器](/nodes/01/LoadMediaPipeFaceLandmarker.md)<br/><code>LoadMediaPipeFaceLandmarker</code> | 功能节点          | 1  | FACE_DETECTION_MODEL             |
| [加载 MoGe 模型](/nodes/01/LoadMoGeModel.md)<br/><code>LoadMoGeModel</code>                                     | 功能节点          | 1  | MOGE_MODEL                       |
| [加载LoRA](/nodes/01/LoraLoader.md) ★<br/><code>LoraLoader</code>                                             | 模型补丁          | 5  | MODEL / CLIP                     |
| [加载LoRA（旁路）（用于调试）](/nodes/01/LoraLoaderBypass.md)<br/><code>LoraLoaderBypass</code>                         | 模型补丁          | 5  | MODEL / CLIP                     |
| [加载LoRA（旁路，仅模型）（用于调试）](/nodes/01/LoraLoaderBypassModelOnly.md)<br/><code>LoraLoaderBypassModelOnly</code>   | 模型补丁          | 3  | MODEL                            |
| [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md) ★<br/><code>LoraLoaderModelOnly</code>                     | 模型补丁          | 3  | MODEL                            |
| [加载 LoRA 模型](/nodes/01/LoraModelLoader.md)<br/><code>LoraModelLoader</code>                                 | 模型补丁          | 4  | MODEL                            |
| [LTXV音频文本编码器加载器](/nodes/01/LTXAVTextEncoderLoader.md)<br/><code>LTXAVTextEncoderLoader</code>               | 文本编码器加载       | 3  | CLIP                             |
| [LTXV音频VAE加载器](/nodes/01/LTXVAudioVAELoader.md)<br/><code>LTXVAudioVAELoader</code>                         | VAE 加载        | 1  | VAE                              |
| [加载模型补丁](/nodes/01/ModelPatchLoader.md)<br/><code>ModelPatchLoader</code>                                   | 功能节点          | 1  | MODEL_PATCH                      |
| [加载光流模型](/nodes/01/OpticalFlowLoader.md)<br/><code>OpticalFlowLoader</code>                                 | 功能节点          | 1  | OPTICAL_FLOW                     |
| [PhotoMaker加载器](/nodes/01/PhotoMakerLoader.md)<br/><code>PhotoMakerLoader</code>                            | 功能节点          | 1  | PHOTOMAKER                       |
| [四重CLIP加载器](/nodes/01/QuadrupleCLIPLoader.md)<br/><code>QuadrupleCLIPLoader</code>                          | 文本编码器加载       | 4  | CLIP                             |
| [加载风格模型](/nodes/01/StyleModelLoader.md) ★<br/><code>StyleModelLoader</code>                                 | 风格模型加载        | 1  | STYLE_MODEL                      |
| [三重CLIP加载器](/nodes/01/TripleCLIPLoader.md) ★<br/><code>TripleCLIPLoader</code>                              | 文本编码器加载       | 3  | CLIP                             |
| [unCLIPCheckpoint加载器](/nodes/01/unCLIPCheckpointLoader.md)<br/><code>unCLIPCheckpointLoader</code>          | 模型加载          | 1  | MODEL / CLIP / VAE / CLIP_VISION |
| [UNet加载器](/nodes/01/UNETLoader.md) ★<br/><code>UNETLoader</code>                                            | 模型加载          | 2  | MODEL                            |
| [加载放大模型](/nodes/01/UpscaleModelLoader.md) ★<br/><code>UpscaleModelLoader</code>                             | 放大模型加载        | 1  | UPSCALE_MODEL                    |
| [加载VAE](/nodes/01/VAELoader.md) ★<br/><code>VAELoader</code>                                                | VAE 加载        | 1  | VAE                              |

### 模型合并 · 专用结构

<span class="catpath">`model/merging/model specific` · 16 个</span>

| 节点                                                                                                                  | 角色   | 参数 | 输出    |
| ------------------------------------------------------------------------------------------------------------------- | ---- | -- | ----- |
| [模型融合（Auraflow ）](/nodes/01/ModelMergeAuraflow.md)<br/><code>ModelMergeAuraflow</code>                              | 模型补丁 | 45 | MODEL |
| [模型融合（Cosmos14B）](/nodes/01/ModelMergeCosmos14B.md)<br/><code>ModelMergeCosmos14B</code>                            | 模型补丁 | 44 | MODEL |
| [模型融合（COsmos7B）](/nodes/01/ModelMergeCosmos7B.md)<br/><code>ModelMergeCosmos7B</code>                               | 模型补丁 | 36 | MODEL |
| [模型融合（CosmosPredict2_14B）](/nodes/01/ModelMergeCosmosPredict2_14B.md)<br/><code>ModelMergeCosmosPredict2_14B</code> | 模型补丁 | 43 | MODEL |
| [模型融合（CosmosPredict2_2B）](/nodes/01/ModelMergeCosmosPredict2_2B.md)<br/><code>ModelMergeCosmosPredict2_2B</code>    | 模型补丁 | 35 | MODEL |
| [模型融合（Flux1）](/nodes/01/ModelMergeFlux1.md)<br/><code>ModelMergeFlux1</code>                                        | 模型补丁 | 65 | MODEL |
| [ModelMergeKrea2](/nodes/01/ModelMergeKrea2.md)<br/><code>ModelMergeKrea2</code>                                    | 模型补丁 | 40 | MODEL |
| [模型融合（LTXV）](/nodes/01/ModelMergeLTXV.md)<br/><code>ModelMergeLTXV</code>                                           | 模型补丁 | 35 | MODEL |
| [模型融合（Mochi预览）](/nodes/01/ModelMergeMochiPreview.md)<br/><code>ModelMergeMochiPreview</code>                        | 模型补丁 | 55 | MODEL |
| [模型融合Qwen图像](/nodes/01/ModelMergeQwenImage.md)<br/><code>ModelMergeQwenImage</code>                                 | 模型补丁 | 68 | MODEL |
| [模型融合（SD1）](/nodes/01/ModelMergeSD1.md)<br/><code>ModelMergeSD1</code>                                              | 模型补丁 | 32 | MODEL |
| [模型合并 SD2](/nodes/01/ModelMergeSD2.md)<br/><code>ModelMergeSD2</code>                                               | 模型补丁 | 32 | MODEL |
| [模型融合（SD35_大）](/nodes/01/ModelMergeSD35_Large.md)<br/><code>ModelMergeSD35_Large</code>                             | 模型补丁 | 46 | MODEL |
| [模型融合（SD3_2B）](/nodes/01/ModelMergeSD3_2B.md)<br/><code>ModelMergeSD3_2B</code>                                     | 模型补丁 | 32 | MODEL |
| [模型融合（SDXL）](/nodes/01/ModelMergeSDXL.md)<br/><code>ModelMergeSDXL</code>                                           | 模型补丁 | 26 | MODEL |
| [模型融合（WAN2.1）](/nodes/01/ModelMergeWAN2_1.md)<br/><code>ModelMergeWAN2_1</code>                                     | 模型补丁 | 48 | MODEL |

### 模型补丁

<span class="catpath">`model/patch` · 14 个</span>

| 节点                                                                                                   | 角色   | 参数 | 输出    |
| ---------------------------------------------------------------------------------------------------- | ---- | -- | ----- |
| [模型稀疏注意力](/nodes/01/BlockSparseAttention.md)<br/><code>BlockSparseAttention</code>                   | 模型补丁 | 9  | MODEL |
| [上下文窗口（手动）](/nodes/01/ContextWindowsManual.md)<br/><code>ContextWindowsManual</code>                 | 模型补丁 | 13 | MODEL |
| [LTXV上下文窗口](/nodes/01/LTXVContextWindows.md)<br/><code>LTXVContextWindows</code>                     | 模型补丁 | 10 | MODEL |
| [模型注意力后端](/nodes/01/ModelAttentionBackend.md)<br/><code>ModelAttentionBackend</code>                 | 模型补丁 | 2  | MODEL |
| [模型噪声尺度](/nodes/01/ModelNoiseScale.md)<br/><code>ModelNoiseScale</code>                              | 模型补丁 | 2  | MODEL |
| [采样算法（AuraFlow）](/nodes/01/ModelSamplingAuraFlow.md) ★<br/><code>ModelSamplingAuraFlow</code>        | 模型补丁 | 3  | MODEL |
| [采样算法（连续EDM）](/nodes/01/ModelSamplingContinuousEDM.md) ★<br/><code>ModelSamplingContinuousEDM</code> | 模型补丁 | 4  | MODEL |
| [采样算法（连续V）](/nodes/01/ModelSamplingContinuousV.md)<br/><code>ModelSamplingContinuousV</code>         | 模型补丁 | 4  | MODEL |
| [采样算法（离散）](/nodes/01/ModelSamplingDiscrete.md) ★<br/><code>ModelSamplingDiscrete</code>              | 模型补丁 | 3  | MODEL |
| [RenormCFG](/nodes/01/RenormCFG.md)<br/><code>RenormCFG</code>                                       | 模型补丁 | 3  | MODEL |
| [缩放CFG](/nodes/01/RescaleCFG.md) ★<br/><code>RescaleCFG</code>                                       | 模型补丁 | 2  | MODEL |
| [缩放ROPE](/nodes/01/ScaleROPE.md)<br/><code>ScaleROPE</code>                                          | 模型补丁 | 7  | MODEL |
| [WAN上下文窗口（手动）](/nodes/01/WanContextWindowsManual.md)<br/><code>WanContextWindowsManual</code>        | 模型补丁 | 10 | MODEL |
| [ZImageFunControlnet](/nodes/01/ZImageFunControlnet.md)<br/><code>ZImageFunControlnet</code>         | 模型补丁 | 9  | MODEL |

### 模型合并

<span class="catpath">`model/merging` · 13 个</span>

| 节点                                                                                                 | 角色      | 参数 | 输出    |
| -------------------------------------------------------------------------------------------------- | ------- | -- | ----- |
| [保存Checkpoint](/nodes/01/CheckpointSave.md) ★<br/><code>CheckpointSave</code>                      | 输出落盘    | 4  | —     |
| [CLIP相加](/nodes/01/CLIPMergeAdd.md)<br/><code>CLIPMergeAdd</code>                                  | CLIP 处理 | 2  | CLIP  |
| [ClipMergeSimple](/nodes/01/CLIPMergeSimple.md) ★<br/><code>CLIPMergeSimple</code>                 | CLIP 处理 | 3  | CLIP  |
| [CLIP相减](/nodes/01/CLIPMergeSubtract.md)<br/><code>CLIPMergeSubtract</code>                        | CLIP 处理 | 3  | CLIP  |
| [ClipSave](/nodes/01/CLIPSave.md)<br/><code>CLIPSave</code>                                        | 输出落盘    | 2  | —     |
| [保存Checkpoint（仅图像）](/nodes/01/ImageOnlyCheckpointSave.md)<br/><code>ImageOnlyCheckpointSave</code> | 输出落盘    | 4  | —     |
| [模型相加](/nodes/01/ModelMergeAdd.md) ★<br/><code>ModelMergeAdd</code>                                | 模型补丁    | 2  | MODEL |
| [模型融合（分块）](/nodes/01/ModelMergeBlocks.md) ★<br/><code>ModelMergeBlocks</code>                      | 模型补丁    | 5  | MODEL |
| [模型融合（简易）](/nodes/01/ModelMergeSimple.md) ★<br/><code>ModelMergeSimple</code>                      | 模型补丁    | 3  | MODEL |
| [模型相减](/nodes/01/ModelMergeSubtract.md) ★<br/><code>ModelMergeSubtract</code>                      | 模型补丁    | 3  | MODEL |
| [保存模型](/nodes/01/ModelSave.md) ★<br/><code>ModelSave</code>                                        | 输出落盘    | 2  | —     |
| [保存 LoRA](/nodes/01/SaveLoRA.md)<br/><code>SaveLoRA</code>                                         | 输出落盘    | 3  | —     |
| [保存VAE](/nodes/01/VAESave.md) ★<br/><code>VAESave</code>                                           | 输出落盘    | 2  | —     |

### 模型补丁 · UNet 增强

<span class="catpath">`model/patch/unet` · 8 个</span>

| 节点                                                                                                           | 角色   | 参数 | 输出    |
| ------------------------------------------------------------------------------------------------------------ | ---- | -- | ----- |
| \[Epsilon缩放]\(/nodes/01/Epsilon Scaling) ★<br/><code>Epsilon Scaling</code>                                  | 模型补丁 | 2  | MODEL |
| [FreeU](/nodes/01/FreeU.md) ★<br/><code>FreeU</code>                                                         | 模型补丁 | 5  | MODEL |
| [FreeU_V2](/nodes/01/FreeU_V2.md) ★<br/><code>FreeU_V2</code>                                                | 模型补丁 | 5  | MODEL |
| [超分块HyperTile](/nodes/01/HyperTile.md) ★<br/><code>HyperTile</code>                                          | 模型补丁 | 5  | MODEL |
| [收缩模型UNET（Kohya Deep Shrink）](/nodes/01/PatchModelAddDownscale.md) ★<br/><code>PatchModelAddDownscale</code> | 模型补丁 | 8  | MODEL |
| [PAG注意力引导](/nodes/01/PerturbedAttentionGuidance.md) ★<br/><code>PerturbedAttentionGuidance</code>            | 模型补丁 | 2  | MODEL |
| [TSR - 时序分数重缩放](/nodes/01/TemporalScoreRescaling.md)<br/><code>TemporalScoreRescaling</code>                 | 模型补丁 | 3  | MODEL |
| [Tome合并模型Token](/nodes/01/TomePatchModel.md) ★<br/><code>TomePatchModel</code>                               | 模型补丁 | 2  | MODEL |

### 模型训练

<span class="catpath">`model/training` · 6 个</span>

| 节点                                                                               | 角色   | 参数 | 输出                          |
| -------------------------------------------------------------------------------- | ---- | -- | --------------------------- |
| [加载训练数据集](/nodes/01/LoadTrainingDataset.md)<br/><code>LoadTrainingDataset</code> | 条件编码 | 1  | LATENT / CONDITIONING       |
| [绘制损失图](/nodes/01/LossGraphNode.md)<br/><code>LossGraphNode</code>               | 输出落盘 | 2  | —                           |
| [制作训练数据集](/nodes/01/MakeTrainingDataset.md)<br/><code>MakeTrainingDataset</code> | 图像编码 | 4  | LATENT / CONDITIONING       |
| [分辨率 Bucket](/nodes/01/ResolutionBucket.md)<br/><code>ResolutionBucket</code>    | 条件修饰 | 2  | LATENT / CONDITIONING       |
| [保存训练数据集](/nodes/01/SaveTrainingDataset.md)<br/><code>SaveTrainingDataset</code> | 输出落盘 | 4  | —                           |
| [训练 LoRA](/nodes/01/TrainLoraNode.md)<br/><code>TrainLoraNode</code>             | 数值读取 | 21 | LORA_MODEL / LOSS_MAP / INT |

### 模型补丁 · Flux

<span class="catpath">`model/patch/flux` · 2 个</span>

| 节点                                                                                | 角色   | 参数 | 输出    |
| --------------------------------------------------------------------------------- | ---- | -- | ----- |
| [采样算法（Flux）](/nodes/01/ModelSamplingFlux.md) ★<br/><code>ModelSamplingFlux</code> | 模型补丁 | 5  | MODEL |
| [USO风格参考](/nodes/01/USOStyleReference.md)<br/><code>USOStyleReference</code>      | 模型补丁 | 3  | MODEL |

### 模型补丁 · MiniMax

<span class="catpath">`model/patch/minimax` · 2 个</span>

| 节点                                                                                                                    | 角色   | 参数 | 输出    |
| --------------------------------------------------------------------------------------------------------------------- | ---- | -- | ----- |
| [应用 MiniMax H3 Fun ControlNet](/nodes/01/MiniMaxH3FunControlNetApply.md)<br/><code>MiniMaxH3FunControlNetApply</code> | 模型补丁 | 9  | MODEL |
| [MiniMax H3 Sigma Shift](/nodes/01/MiniMaxH3SigmaShift.md)<br/><code>MiniMaxH3SigmaShift</code>                       | 模型补丁 | 3  | MODEL |

### 模型补丁 · Anima

<span class="catpath">`model/patch/anima` · 1 个</span>

| 节点                                                                                 | 角色   | 参数 | 输出    |
| ---------------------------------------------------------------------------------- | ---- | -- | ----- |
| [应用 Anima LLLite](/nodes/01/AnimaLLLiteApply.md)<br/><code>AnimaLLLiteApply</code> | 模型补丁 | 7  | MODEL |

### 模型补丁 · Chroma Radiance

<span class="catpath">`model/patch/chroma radiance` · 1 个</span>

| 节点                                                                                            | 角色   | 参数 | 输出    |
| --------------------------------------------------------------------------------------------- | ---- | -- | ----- |
| [ChromaRadiance选项](/nodes/01/ChromaRadianceOptions.md)<br/><code>ChromaRadianceOptions</code> | 模型补丁 | 6  | MODEL |

### 模型补丁 · HiDream

<span class="catpath">`model/patch/hidream` · 1 个</span>

| 节点                                                                                                         | 角色   | 参数 | 输出    |
| ---------------------------------------------------------------------------------------------------------- | ---- | -- | ----- |
| [HiDream-O1 补丁缝隙平滑](/nodes/01/HiDreamO1PatchSeamSmoothing.md)<br/><code>HiDreamO1PatchSeamSmoothing</code> | 模型补丁 | 7  | MODEL |

### 模型补丁 · LTXV

<span class="catpath">`model/patch/ltxv` · 1 个</span>

| 节点                                                                              | 角色   | 参数 | 输出    |
| ------------------------------------------------------------------------------- | ---- | -- | ----- |
| [采样算法（LTXV）](/nodes/01/ModelSamplingLTXV.md)<br/><code>ModelSamplingLTXV</code> | 模型补丁 | 4  | MODEL |

### 模型补丁 · Qwen-Image

<span class="catpath">`model/patch/qwen` · 1 个</span>

| 节点                                                                                                                      | 角色   | 参数 | 输出    |
| ----------------------------------------------------------------------------------------------------------------------- | ---- | -- | ----- |
| [QwenImageDiffsynthControlnet](/nodes/01/QwenImageDiffsynthControlnet.md)<br/><code>QwenImageDiffsynthControlnet</code> | 模型补丁 | 8  | MODEL |

### 模型补丁 · SenseNova

<span class="catpath">`model/patch/sensenova` · 1 个</span>

| 节点                                                                                                | 角色   | 参数 | 输出    |
| ------------------------------------------------------------------------------------------------- | ---- | -- | ----- |
| [SenseNova 采样选项](/nodes/01/SenseNovaSamplingOptions.md)<br/><code>SenseNovaSamplingOptions</code> | 模型补丁 | 2  | MODEL |

### 模型补丁 · Stable Cascade

<span class="catpath">`model/patch/stable cascade` · 1 个</span>

| 节点                                                                                                          | 角色   | 参数 | 输出    |
| ----------------------------------------------------------------------------------------------------------- | ---- | -- | ----- |
| [采样算法（Stable Cascade）](/nodes/01/ModelSamplingStableCascade.md)<br/><code>ModelSamplingStableCascade</code> | 模型补丁 | 2  | MODEL |

### 模型补丁 · Stable Diffusion

<span class="catpath">`model/patch/stable diffusion` · 1 个</span>

| 节点                                                                             | 角色   | 参数 | 输出    |
| ------------------------------------------------------------------------------ | ---- | -- | ----- |
| [采样算法（SD3）](/nodes/01/ModelSamplingSD3.md) ★<br/><code>ModelSamplingSD3</code> | 模型补丁 | 2  | MODEL |

### 模型补丁 · SUPIR

<span class="catpath">`model/patch/supir` · 1 个</span>

| 节点                                                                | 角色   | 参数 | 输出    |
| ----------------------------------------------------------------- | ---- | -- | ----- |
| [SUPIRApply](/nodes/01/SUPIRApply.md)<br/><code>SUPIRApply</code> | 模型补丁 | 8  | MODEL |

### 模型补丁 · Wan

<span class="catpath">`model/patch/wan` · 1 个</span>

| 节点                                                                                                       | 角色   | 参数 | 输出    |
| -------------------------------------------------------------------------------------------------------- | ---- | -- | ----- |
| [应用 Wan Uni3C ControlNet](/nodes/01/WanUni3CControlnetApply.md)<br/><code>WanUni3CControlnetApply</code> | 模型补丁 | 7  | MODEL |

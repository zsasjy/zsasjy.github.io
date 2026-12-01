> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 全部节点索引

按 12 章分组，共 679 个节点，★ 为高频节点。

## 01 模型加载与合并

| 节点                                                                                                                      | 分类                           | 角色            | 参数 |
| ----------------------------------------------------------------------------------------------------------------------- | ---------------------------- | ------------- | -- |
| [加载音频编码器](/nodes/01/AudioEncoderLoader.md)<br/><code>AudioEncoderLoader</code>                                          | model/loaders                | 功能节点          | 1  |
| [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) ★<br/><code>CheckpointLoader</code>                                 | model/loaders                | 模型加载          | 2  |
| [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) ★<br/><code>CheckpointLoaderSimple</code>                      | model/loaders                | 模型加载          | 1  |
| [ClipLoader](/nodes/01/CLIPLoader.md) ★<br/><code>CLIPLoader</code>                                                     | model/loaders                | 文本编码器加载       | 3  |
| [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) ★<br/><code>CLIPVisionLoader</code>                                           | model/loaders                | 视觉编码器加载       | 1  |
| [加载条件](/nodes/01/ConditioningLoader.md)<br/><code>ConditioningLoader</code>                                             | model/loaders                | 条件编码          | 1  |
| [加载ControlNet模型](/nodes/01/ControlNetLoader.md) ★<br/><code>ControlNetLoader</code>                                     | model/loaders                | ControlNet 加载 | 1  |
| [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) ★<br/><code>DiffControlNetLoader</code>                       | model/loaders                | ControlNet 加载 | 2  |
| [Diffusers加载器](/nodes/01/DiffusersLoader.md) ★<br/><code>DiffusersLoader</code>                                         | model/loaders                | 模型加载          | 1  |
| [双CLIP加载器](/nodes/01/DualCLIPLoader.md) ★<br/><code>DualCLIPLoader</code>                                               | model/loaders                | 文本编码器加载       | 4  |
| [加载帧插值模型](/nodes/01/FrameInterpolationModelLoader.md)<br/><code>FrameInterpolationModelLoader</code>                    | model/loaders                | 功能节点          | 1  |
| [GLIGEN加载器](/nodes/01/GLIGENLoader.md)<br/><code>GLIGENLoader</code>                                                    | model/loaders                | 功能节点          | 1  |
| [超网络加载器](/nodes/01/HypernetworkLoader.md) ★<br/><code>HypernetworkLoader</code>                                         | model/loaders                | 模型补丁          | 3  |
| [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) ★<br/><code>ImageOnlyCheckpointLoader</code>               | model/loaders                | 模型加载          | 1  |
| [加载Latent放大模型](/nodes/01/LatentUpscaleModelLoader.md)<br/><code>LatentUpscaleModelLoader</code>                         | model/loaders                | 功能节点          | 1  |
| [加载背景移除模型](/nodes/01/LoadBackgroundRemovalModel.md)<br/><code>LoadBackgroundRemovalModel</code>                         | model/loaders                | 功能节点          | 1  |
| [Load Depth Anything 3](/nodes/01/LoadDA3Model.md)<br/><code>LoadDA3Model</code>                                        | model/loaders                | 功能节点          | 2  |
| [Load LoRA (Model)](/nodes/01/LoadLoraModel.md)<br/><code>LoadLoraModel</code>                                          | model/loaders                | 模型补丁          | 2  |
| [Load LoRA (Text Encoder)](/nodes/01/LoadLoraTextEncoder.md)<br/><code>LoadLoraTextEncoder</code>                       | model/loaders                | CLIP 处理       | 2  |
| [加载 MediaPipe 人脸标记器](/nodes/01/LoadMediaPipeFaceLandmarker.md)<br/><code>LoadMediaPipeFaceLandmarker</code>             | model/loaders                | 功能节点          | 1  |
| [加载 MoGe 模型](/nodes/01/LoadMoGeModel.md)<br/><code>LoadMoGeModel</code>                                                 | model/loaders                | 功能节点          | 1  |
| [加载LoRA](/nodes/01/LoraLoader.md) ★<br/><code>LoraLoader</code>                                                         | model/loaders                | 模型补丁          | 5  |
| [加载LoRA（旁路）（用于调试）](/nodes/01/LoraLoaderBypass.md)<br/><code>LoraLoaderBypass</code>                                     | model/loaders                | 模型补丁          | 5  |
| [加载LoRA（旁路，仅模型）（用于调试）](/nodes/01/LoraLoaderBypassModelOnly.md)<br/><code>LoraLoaderBypassModelOnly</code>               | model/loaders                | 模型补丁          | 3  |
| [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md) ★<br/><code>LoraLoaderModelOnly</code>                                 | model/loaders                | 模型补丁          | 3  |
| [加载 LoRA 模型](/nodes/01/LoraModelLoader.md)<br/><code>LoraModelLoader</code>                                             | model/loaders                | 模型补丁          | 4  |
| [LTXV音频文本编码器加载器](/nodes/01/LTXAVTextEncoderLoader.md)<br/><code>LTXAVTextEncoderLoader</code>                           | model/loaders                | 文本编码器加载       | 3  |
| [LTXV音频VAE加载器](/nodes/01/LTXVAudioVAELoader.md)<br/><code>LTXVAudioVAELoader</code>                                     | model/loaders                | VAE 加载        | 1  |
| [加载模型补丁](/nodes/01/ModelPatchLoader.md)<br/><code>ModelPatchLoader</code>                                               | model/loaders                | 功能节点          | 1  |
| [加载光流模型](/nodes/01/OpticalFlowLoader.md)<br/><code>OpticalFlowLoader</code>                                             | model/loaders                | 功能节点          | 1  |
| [PhotoMaker加载器](/nodes/01/PhotoMakerLoader.md)<br/><code>PhotoMakerLoader</code>                                        | model/loaders                | 功能节点          | 1  |
| [四重CLIP加载器](/nodes/01/QuadrupleCLIPLoader.md)<br/><code>QuadrupleCLIPLoader</code>                                      | model/loaders                | 文本编码器加载       | 4  |
| [加载风格模型](/nodes/01/StyleModelLoader.md) ★<br/><code>StyleModelLoader</code>                                             | model/loaders                | 风格模型加载        | 1  |
| [三重CLIP加载器](/nodes/01/TripleCLIPLoader.md) ★<br/><code>TripleCLIPLoader</code>                                          | model/loaders                | 文本编码器加载       | 3  |
| [unCLIPCheckpoint加载器](/nodes/01/unCLIPCheckpointLoader.md)<br/><code>unCLIPCheckpointLoader</code>                      | model/loaders                | 模型加载          | 1  |
| [UNet加载器](/nodes/01/UNETLoader.md) ★<br/><code>UNETLoader</code>                                                        | model/loaders                | 模型加载          | 2  |
| [加载放大模型](/nodes/01/UpscaleModelLoader.md) ★<br/><code>UpscaleModelLoader</code>                                         | model/loaders                | 放大模型加载        | 1  |
| [加载VAE](/nodes/01/VAELoader.md) ★<br/><code>VAELoader</code>                                                            | model/loaders                | VAE 加载        | 1  |
| [保存Checkpoint](/nodes/01/CheckpointSave.md) ★<br/><code>CheckpointSave</code>                                           | model/merging                | 输出落盘          | 4  |
| [CLIP相加](/nodes/01/CLIPMergeAdd.md)<br/><code>CLIPMergeAdd</code>                                                       | model/merging                | CLIP 处理       | 2  |
| [ClipMergeSimple](/nodes/01/CLIPMergeSimple.md) ★<br/><code>CLIPMergeSimple</code>                                      | model/merging                | CLIP 处理       | 3  |
| [CLIP相减](/nodes/01/CLIPMergeSubtract.md)<br/><code>CLIPMergeSubtract</code>                                             | model/merging                | CLIP 处理       | 3  |
| [ClipSave](/nodes/01/CLIPSave.md)<br/><code>CLIPSave</code>                                                             | model/merging                | 输出落盘          | 2  |
| [保存Checkpoint（仅图像）](/nodes/01/ImageOnlyCheckpointSave.md)<br/><code>ImageOnlyCheckpointSave</code>                      | model/merging                | 输出落盘          | 4  |
| [模型相加](/nodes/01/ModelMergeAdd.md) ★<br/><code>ModelMergeAdd</code>                                                     | model/merging                | 模型补丁          | 2  |
| [模型融合（分块）](/nodes/01/ModelMergeBlocks.md) ★<br/><code>ModelMergeBlocks</code>                                           | model/merging                | 模型补丁          | 5  |
| [模型融合（简易）](/nodes/01/ModelMergeSimple.md) ★<br/><code>ModelMergeSimple</code>                                           | model/merging                | 模型补丁          | 3  |
| [模型相减](/nodes/01/ModelMergeSubtract.md) ★<br/><code>ModelMergeSubtract</code>                                           | model/merging                | 模型补丁          | 3  |
| [保存模型](/nodes/01/ModelSave.md) ★<br/><code>ModelSave</code>                                                             | model/merging                | 输出落盘          | 2  |
| [保存 LoRA](/nodes/01/SaveLoRA.md)<br/><code>SaveLoRA</code>                                                              | model/merging                | 输出落盘          | 3  |
| [保存VAE](/nodes/01/VAESave.md) ★<br/><code>VAESave</code>                                                                | model/merging                | 输出落盘          | 2  |
| [模型融合（Auraflow ）](/nodes/01/ModelMergeAuraflow.md)<br/><code>ModelMergeAuraflow</code>                                  | model/merging/model specific | 模型补丁          | 45 |
| [模型融合（Cosmos14B）](/nodes/01/ModelMergeCosmos14B.md)<br/><code>ModelMergeCosmos14B</code>                                | model/merging/model specific | 模型补丁          | 44 |
| [模型融合（COsmos7B）](/nodes/01/ModelMergeCosmos7B.md)<br/><code>ModelMergeCosmos7B</code>                                   | model/merging/model specific | 模型补丁          | 36 |
| [模型融合（CosmosPredict2_14B）](/nodes/01/ModelMergeCosmosPredict2_14B.md)<br/><code>ModelMergeCosmosPredict2_14B</code>     | model/merging/model specific | 模型补丁          | 43 |
| [模型融合（CosmosPredict2_2B）](/nodes/01/ModelMergeCosmosPredict2_2B.md)<br/><code>ModelMergeCosmosPredict2_2B</code>        | model/merging/model specific | 模型补丁          | 35 |
| [模型融合（Flux1）](/nodes/01/ModelMergeFlux1.md)<br/><code>ModelMergeFlux1</code>                                            | model/merging/model specific | 模型补丁          | 65 |
| [ModelMergeKrea2](/nodes/01/ModelMergeKrea2.md)<br/><code>ModelMergeKrea2</code>                                        | model/merging/model specific | 模型补丁          | 40 |
| [模型融合（LTXV）](/nodes/01/ModelMergeLTXV.md)<br/><code>ModelMergeLTXV</code>                                               | model/merging/model specific | 模型补丁          | 35 |
| [模型融合（Mochi预览）](/nodes/01/ModelMergeMochiPreview.md)<br/><code>ModelMergeMochiPreview</code>                            | model/merging/model specific | 模型补丁          | 55 |
| [模型融合Qwen图像](/nodes/01/ModelMergeQwenImage.md)<br/><code>ModelMergeQwenImage</code>                                     | model/merging/model specific | 模型补丁          | 68 |
| [模型融合（SD1）](/nodes/01/ModelMergeSD1.md)<br/><code>ModelMergeSD1</code>                                                  | model/merging/model specific | 模型补丁          | 32 |
| [模型合并 SD2](/nodes/01/ModelMergeSD2.md)<br/><code>ModelMergeSD2</code>                                                   | model/merging/model specific | 模型补丁          | 32 |
| [模型融合（SD35_大）](/nodes/01/ModelMergeSD35_Large.md)<br/><code>ModelMergeSD35_Large</code>                                 | model/merging/model specific | 模型补丁          | 46 |
| [模型融合（SD3_2B）](/nodes/01/ModelMergeSD3_2B.md)<br/><code>ModelMergeSD3_2B</code>                                         | model/merging/model specific | 模型补丁          | 32 |
| [模型融合（SDXL）](/nodes/01/ModelMergeSDXL.md)<br/><code>ModelMergeSDXL</code>                                               | model/merging/model specific | 模型补丁          | 26 |
| [模型融合（WAN2.1）](/nodes/01/ModelMergeWAN2_1.md)<br/><code>ModelMergeWAN2_1</code>                                         | model/merging/model specific | 模型补丁          | 48 |
| [模型稀疏注意力](/nodes/01/BlockSparseAttention.md)<br/><code>BlockSparseAttention</code>                                      | model/patch                  | 模型补丁          | 9  |
| [上下文窗口（手动）](/nodes/01/ContextWindowsManual.md)<br/><code>ContextWindowsManual</code>                                    | model/patch                  | 模型补丁          | 13 |
| [LTXV上下文窗口](/nodes/01/LTXVContextWindows.md)<br/><code>LTXVContextWindows</code>                                        | model/patch                  | 模型补丁          | 10 |
| [模型注意力后端](/nodes/01/ModelAttentionBackend.md)<br/><code>ModelAttentionBackend</code>                                    | model/patch                  | 模型补丁          | 2  |
| [模型噪声尺度](/nodes/01/ModelNoiseScale.md)<br/><code>ModelNoiseScale</code>                                                 | model/patch                  | 模型补丁          | 2  |
| [采样算法（AuraFlow）](/nodes/01/ModelSamplingAuraFlow.md) ★<br/><code>ModelSamplingAuraFlow</code>                           | model/patch                  | 模型补丁          | 3  |
| [采样算法（连续EDM）](/nodes/01/ModelSamplingContinuousEDM.md) ★<br/><code>ModelSamplingContinuousEDM</code>                    | model/patch                  | 模型补丁          | 4  |
| [采样算法（连续V）](/nodes/01/ModelSamplingContinuousV.md)<br/><code>ModelSamplingContinuousV</code>                            | model/patch                  | 模型补丁          | 4  |
| [采样算法（离散）](/nodes/01/ModelSamplingDiscrete.md) ★<br/><code>ModelSamplingDiscrete</code>                                 | model/patch                  | 模型补丁          | 3  |
| [RenormCFG](/nodes/01/RenormCFG.md)<br/><code>RenormCFG</code>                                                          | model/patch                  | 模型补丁          | 3  |
| [缩放CFG](/nodes/01/RescaleCFG.md) ★<br/><code>RescaleCFG</code>                                                          | model/patch                  | 模型补丁          | 2  |
| [缩放ROPE](/nodes/01/ScaleROPE.md)<br/><code>ScaleROPE</code>                                                             | model/patch                  | 模型补丁          | 7  |
| [WAN上下文窗口（手动）](/nodes/01/WanContextWindowsManual.md)<br/><code>WanContextWindowsManual</code>                           | model/patch                  | 模型补丁          | 10 |
| [ZImageFunControlnet](/nodes/01/ZImageFunControlnet.md)<br/><code>ZImageFunControlnet</code>                            | model/patch                  | 模型补丁          | 9  |
| [应用 Anima LLLite](/nodes/01/AnimaLLLiteApply.md)<br/><code>AnimaLLLiteApply</code>                                      | model/patch/anima            | 模型补丁          | 7  |
| [ChromaRadiance选项](/nodes/01/ChromaRadianceOptions.md)<br/><code>ChromaRadianceOptions</code>                           | model/patch/chroma radiance  | 模型补丁          | 6  |
| [采样算法（Flux）](/nodes/01/ModelSamplingFlux.md) ★<br/><code>ModelSamplingFlux</code>                                       | model/patch/flux             | 模型补丁          | 5  |
| [USO风格参考](/nodes/01/USOStyleReference.md)<br/><code>USOStyleReference</code>                                            | model/patch/flux             | 模型补丁          | 3  |
| [HiDream-O1 补丁缝隙平滑](/nodes/01/HiDreamO1PatchSeamSmoothing.md)<br/><code>HiDreamO1PatchSeamSmoothing</code>              | model/patch/hidream          | 模型补丁          | 7  |
| [采样算法（LTXV）](/nodes/01/ModelSamplingLTXV.md)<br/><code>ModelSamplingLTXV</code>                                         | model/patch/ltxv             | 模型补丁          | 4  |
| [应用 MiniMax H3 Fun ControlNet](/nodes/01/MiniMaxH3FunControlNetApply.md)<br/><code>MiniMaxH3FunControlNetApply</code>   | model/patch/minimax          | 模型补丁          | 9  |
| [MiniMax H3 Sigma Shift](/nodes/01/MiniMaxH3SigmaShift.md)<br/><code>MiniMaxH3SigmaShift</code>                         | model/patch/minimax          | 模型补丁          | 3  |
| [QwenImageDiffsynthControlnet](/nodes/01/QwenImageDiffsynthControlnet.md)<br/><code>QwenImageDiffsynthControlnet</code> | model/patch/qwen             | 模型补丁          | 8  |
| [SenseNova 采样选项](/nodes/01/SenseNovaSamplingOptions.md)<br/><code>SenseNovaSamplingOptions</code>                       | model/patch/sensenova        | 模型补丁          | 2  |
| [采样算法（Stable Cascade）](/nodes/01/ModelSamplingStableCascade.md)<br/><code>ModelSamplingStableCascade</code>             | model/patch/stable cascade   | 模型补丁          | 2  |
| [采样算法（SD3）](/nodes/01/ModelSamplingSD3.md) ★<br/><code>ModelSamplingSD3</code>                                          | model/patch/stable diffusion | 模型补丁          | 2  |
| [SUPIRApply](/nodes/01/SUPIRApply.md)<br/><code>SUPIRApply</code>                                                       | model/patch/supir            | 模型补丁          | 8  |
| \[Epsilon缩放]\(/nodes/01/Epsilon Scaling) ★<br/><code>Epsilon Scaling</code>                                             | model/patch/unet             | 模型补丁          | 2  |
| [FreeU](/nodes/01/FreeU.md) ★<br/><code>FreeU</code>                                                                    | model/patch/unet             | 模型补丁          | 5  |
| [FreeU_V2](/nodes/01/FreeU_V2.md) ★<br/><code>FreeU_V2</code>                                                           | model/patch/unet             | 模型补丁          | 5  |
| [超分块HyperTile](/nodes/01/HyperTile.md) ★<br/><code>HyperTile</code>                                                     | model/patch/unet             | 模型补丁          | 5  |
| [收缩模型UNET（Kohya Deep Shrink）](/nodes/01/PatchModelAddDownscale.md) ★<br/><code>PatchModelAddDownscale</code>            | model/patch/unet             | 模型补丁          | 8  |
| [PAG注意力引导](/nodes/01/PerturbedAttentionGuidance.md) ★<br/><code>PerturbedAttentionGuidance</code>                       | model/patch/unet             | 模型补丁          | 2  |
| [TSR - 时序分数重缩放](/nodes/01/TemporalScoreRescaling.md)<br/><code>TemporalScoreRescaling</code>                            | model/patch/unet             | 模型补丁          | 3  |
| [Tome合并模型Token](/nodes/01/TomePatchModel.md) ★<br/><code>TomePatchModel</code>                                          | model/patch/unet             | 模型补丁          | 2  |
| [应用 Wan Uni3C ControlNet](/nodes/01/WanUni3CControlnetApply.md)<br/><code>WanUni3CControlnetApply</code>                | model/patch/wan              | 模型补丁          | 7  |
| [加载训练数据集](/nodes/01/LoadTrainingDataset.md)<br/><code>LoadTrainingDataset</code>                                        | model/training               | 条件编码          | 1  |
| [绘制损失图](/nodes/01/LossGraphNode.md)<br/><code>LossGraphNode</code>                                                      | model/training               | 输出落盘          | 2  |
| [制作训练数据集](/nodes/01/MakeTrainingDataset.md)<br/><code>MakeTrainingDataset</code>                                        | model/training               | 图像编码          | 4  |
| [分辨率 Bucket](/nodes/01/ResolutionBucket.md)<br/><code>ResolutionBucket</code>                                           | model/training               | 条件修饰          | 2  |
| [保存训练数据集](/nodes/01/SaveTrainingDataset.md)<br/><code>SaveTrainingDataset</code>                                        | model/training               | 输出落盘          | 4  |
| [训练 LoRA](/nodes/01/TrainLoraNode.md)<br/><code>TrainLoraNode</code>                                                    | model/training               | 数值读取          | 21 |

## 02 采样与引导

| 节点                                                                                                            | 分类                        | 角色    | 参数 |
| ------------------------------------------------------------------------------------------------------------- | ------------------------- | ----- | -- |
| [K采样器](/nodes/02/KSampler.md) ★<br/><code>KSampler</code>                                                     | model/sampling            | 采样器   | 10 |
| [K采样器（高级）](/nodes/02/KSamplerAdvanced.md) ★<br/><code>KSamplerAdvanced</code>                                 | model/sampling            | 采样器   | 13 |
| [自适应投影引导](/nodes/02/APG.md)<br/><code>APG</code>                                                              | model/sampling/custom     | 模型补丁  | 4  |
| [自定义采样器](/nodes/02/SamplerCustom.md) ★<br/><code>SamplerCustom</code>                                         | model/sampling/custom     | 采样器   | 9  |
| [自定义采样器（高级）](/nodes/02/SamplerCustomAdvanced.md) ★<br/><code>SamplerCustomAdvanced</code>                     | model/sampling/custom     | 采样器   | 5  |
| [基本引导器](/nodes/02/BasicGuider.md) ★<br/><code>BasicGuider</code>                                              | model/sampling/guiders    | 引导器   | 2  |
| [CFG引导器](/nodes/02/CFGGuider.md) ★<br/><code>CFGGuider</code>                                                 | model/sampling/guiders    | 引导器   | 4  |
| [CFG 覆盖](/nodes/02/CFGOverride.md)<br/><code>CFGOverride</code>                                               | model/sampling/guiders    | 模型补丁  | 4  |
| [双CFG引导器](/nodes/02/DualCFGGuider.md) ★<br/><code>DualCFGGuider</code>                                        | model/sampling/guiders    | 引导器   | 7  |
| [双模型 CFG 指导器](/nodes/02/DualModelGuider.md)<br/><code>DualModelGuider</code>                                  | model/sampling/guiders    | 引导器   | 5  |
| [LTXV 双CFG引导器](/nodes/02/LTXVDualCFGGuider.md)<br/><code>LTXVDualCFGGuider</code>                             | model/sampling/guiders    | 引导器   | 5  |
| [视频线性CFG引导](/nodes/02/VideoLinearCFGGuidance.md)<br/><code>VideoLinearCFGGuidance</code>                      | model/sampling/guiders    | 模型补丁  | 2  |
| [视频三角形CFG引导](/nodes/02/VideoTriangleCFGGuidance.md)<br/><code>VideoTriangleCFGGuidance</code>                 | model/sampling/guiders    | 模型补丁  | 2  |
| [添加噪波](/nodes/02/AddNoise.md) ★<br/><code>AddNoise</code>                                                     | model/sampling/noise      | 采样器   | 4  |
| [禁用噪波](/nodes/02/DisableNoise.md) ★<br/><code>DisableNoise</code>                                             | model/sampling/noise      | 噪声源   | 0  |
| [随机噪波](/nodes/02/RandomNoise.md) ★<br/><code>RandomNoise</code>                                               | model/sampling/noise      | 噪声源   | 1  |
| [K采样器选择](/nodes/02/KSamplerSelect.md) ★<br/><code>KSamplerSelect</code>                                       | model/sampling/samplers   | 采样器对象 | 1  |
| [采样器 AR 视频](/nodes/02/SamplerARVideo.md)<br/><code>SamplerARVideo</code>                                      | model/sampling/samplers   | 采样器对象 | 1  |
| [DPMAdaptative采样器](/nodes/02/SamplerDPMAdaptative.md) ★<br/><code>SamplerDPMAdaptative</code>                 | model/sampling/samplers   | 采样器对象 | 10 |
| [DPMPP_2M_SDE采样器](/nodes/02/SamplerDPMPP_2M_SDE.md) ★<br/><code>SamplerDPMPP_2M_SDE</code>                    | model/sampling/samplers   | 采样器对象 | 4  |
| [DPMPP_2S_Ancestral采样器](/nodes/02/SamplerDPMPP_2S_Ancestral.md)<br/><code>SamplerDPMPP_2S_Ancestral</code>    | model/sampling/samplers   | 采样器对象 | 2  |
| [DPMPP_3M_SDE采样器](/nodes/02/SamplerDPMPP_3M_SDE.md) ★<br/><code>SamplerDPMPP_3M_SDE</code>                    | model/sampling/samplers   | 采样器对象 | 3  |
| [DPMPP_SDE采样器](/nodes/02/SamplerDPMPP_SDE.md)<br/><code>SamplerDPMPP_SDE</code>                               | model/sampling/samplers   | 采样器对象 | 4  |
| [ER_SDE采样器](/nodes/02/SamplerER_SDE.md)<br/><code>SamplerER_SDE</code>                                        | model/sampling/samplers   | 采样器对象 | 4  |
| [EulerAncestral采样器](/nodes/02/SamplerEulerAncestral.md) ★<br/><code>SamplerEulerAncestral</code>              | model/sampling/samplers   | 采样器对象 | 2  |
| [EulerAncestralCFG++采样器](/nodes/02/SamplerEulerAncestralCFGPP.md)<br/><code>SamplerEulerAncestralCFGPP</code> | model/sampling/samplers   | 采样器对象 | 2  |
| [SamplerLCM](/nodes/02/SamplerLCM.md) ★<br/><code>SamplerLCM</code>                                           | model/sampling/samplers   | 采样器对象 | 3  |
| [LCM缩放采样器](/nodes/02/SamplerLCMUpscale.md)<br/><code>SamplerLCMUpscale</code>                                 | model/sampling/samplers   | 采样器对象 | 3  |
| [LMS采样器](/nodes/02/SamplerLMS.md)<br/><code>SamplerLMS</code>                                                 | model/sampling/samplers   | 采样器对象 | 1  |
| [SASolver采样器](/nodes/02/SamplerSASolver.md)<br/><code>SamplerSASolver</code>                                  | model/sampling/samplers   | 采样器对象 | 9  |
| [SEEDS2采样器](/nodes/02/SamplerSEEDS2.md)<br/><code>SamplerSEEDS2</code>                                        | model/sampling/samplers   | 采样器对象 | 4  |
| [VOIDSampler](/nodes/02/VOIDSampler.md)<br/><code>VOIDSampler</code>                                          | model/sampling/samplers   | 采样器对象 | 0  |
| [AlignYourSteps调度器](/nodes/02/AlignYourStepsScheduler.md)<br/><code>AlignYourStepsScheduler</code>            | model/sampling/schedulers | 噪声调度表 | 3  |
| [基本调度器](/nodes/02/BasicScheduler.md) ★<br/><code>BasicScheduler</code>                                        | model/sampling/schedulers | 噪声调度表 | 4  |
| [Beta采样调度器](/nodes/02/BetaSamplingScheduler.md)<br/><code>BetaSamplingScheduler</code>                        | model/sampling/schedulers | 噪声调度表 | 4  |
| [Exponential调度器](/nodes/02/ExponentialScheduler.md)<br/><code>ExponentialScheduler</code>                     | model/sampling/schedulers | 噪声调度表 | 3  |
| [Flux2调度器](/nodes/02/Flux2Scheduler.md)<br/><code>Flux2Scheduler</code>                                       | model/sampling/schedulers | 噪声调度表 | 3  |
| [GITS调度器](/nodes/02/GITSScheduler.md)<br/><code>GITSScheduler</code>                                          | model/sampling/schedulers | 噪声调度表 | 3  |
| [Ideogram 4 调度器](/nodes/02/Ideogram4Scheduler.md)<br/><code>Ideogram4Scheduler</code>                         | model/sampling/schedulers | 噪声调度表 | 5  |
| [Karras调度器](/nodes/02/KarrasScheduler.md) ★<br/><code>KarrasScheduler</code>                                  | model/sampling/schedulers | 噪声调度表 | 4  |
| [Laplace调度器](/nodes/02/LaplaceScheduler.md)<br/><code>LaplaceScheduler</code>                                 | model/sampling/schedulers | 噪声调度表 | 5  |
| [LTXV调度器](/nodes/02/LTXVScheduler.md)<br/><code>LTXVScheduler</code>                                          | model/sampling/schedulers | 噪声调度表 | 6  |
| [OptimalSteps调度器](/nodes/02/OptimalStepsScheduler.md)<br/><code>OptimalStepsScheduler</code>                  | model/sampling/schedulers | 噪声调度表 | 3  |
| [Polyexponential调度器](/nodes/02/PolyexponentialScheduler.md)<br/><code>PolyexponentialScheduler</code>         | model/sampling/schedulers | 噪声调度表 | 4  |
| [SDTurbo调度器](/nodes/02/SDTurboScheduler.md)<br/><code>SDTurboScheduler</code>                                 | model/sampling/schedulers | 噪声调度表 | 3  |
| [VPS调度器](/nodes/02/VPScheduler.md)<br/><code>VPScheduler</code>                                               | model/sampling/schedulers | 噪声调度表 | 4  |
| [插值扩展Sigmas](/nodes/02/ExtendIntermediateSigmas.md)<br/><code>ExtendIntermediateSigmas</code>                 | model/sampling/sigmas     | 噪声调度表 | 5  |
| [翻转Sigma](/nodes/02/FlipSigmas.md) ★<br/><code>FlipSigmas</code>                                              | model/sampling/sigmas     | 噪声调度表 | 1  |
| [自定义Sigmas](/nodes/02/ManualSigmas.md) ★<br/><code>ManualSigmas</code>                                        | model/sampling/sigmas     | 噪声调度表 | 1  |
| [采样比到Sigma](/nodes/02/SamplingPercentToSigma.md)<br/><code>SamplingPercentToSigma</code>                      | model/sampling/sigmas     | 数值读取  | 3  |
| [设置第一个Sigma](/nodes/02/SetFirstSigma.md) ★<br/><code>SetFirstSigma</code>                                     | model/sampling/sigmas     | 噪声调度表 | 2  |
| [分离Sigma](/nodes/02/SplitSigmas.md) ★<br/><code>SplitSigmas</code>                                            | model/sampling/sigmas     | 噪声调度表 | 2  |
| [分离Sigma降噪](/nodes/02/SplitSigmasDenoise.md) ★<br/><code>SplitSigmasDenoise</code>                            | model/sampling/sigmas     | 噪声调度表 | 2  |

## 03 条件编码

| 节点                                                                                                                              | 分类                                           | 角色            | 参数 |
| ------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------- | ------------- | -- |
| [音频编码器编码](/nodes/03/AudioEncoderEncode.md)<br/><code>AudioEncoderEncode</code>                                                  | model/conditioning                           | 功能节点          | 2  |
| [ClipSetLastLayer](/nodes/03/CLIPSetLastLayer.md) ★<br/><code>CLIPSetLastLayer</code>                                           | model/conditioning                           | CLIP 处理       | 2  |
| [ClipTextEncode](/nodes/03/CLIPTextEncode.md) ★<br/><code>CLIPTextEncode</code>                                                 | model/conditioning                           | 条件编码          | 2  |
| [CLIP文本编码(ControlNet)](/nodes/03/CLIPTextEncodeControlnet.md)<br/><code>CLIPTextEncodeControlnet</code>                         | model/conditioning                           | 条件修饰          | 3  |
| [CLIP视觉编码](/nodes/03/CLIPVisionEncode.md) ★<br/><code>CLIPVisionEncode</code>                                                   | model/conditioning                           | 视觉编码          | 3  |
| [内补模型条件](/nodes/03/InpaintModelConditioning.md) ★<br/><code>InpaintModelConditioning</code>                                     | model/conditioning                           | 条件修饰          | 6  |
| [规格化视频Latent](/nodes/03/NormalizeVideoLatentStart.md)<br/><code>NormalizeVideoLatentStart</code>                                | model/conditioning                           | 潜空间处理         | 3  |
| [PiD 条件处理](/nodes/03/PiDConditioning.md)<br/><code>PiDConditioning</code>                                                       | model/conditioning                           | 条件修饰          | 4  |
| [参考Latent](/nodes/03/ReferenceLatent.md) ★<br/><code>ReferenceLatent</code>                                                     | model/conditioning                           | 条件修饰          | 2  |
| [多参考潜空间](/nodes/03/ReferenceMultiLatent.md)<br/><code>ReferenceMultiLatent</code>                                               | model/conditioning                           | 条件修饰          | 5  |
| [ReferenceTimbreAudio](/nodes/03/ReferenceTimbreAudio.md)<br/><code>ReferenceTimbreAudio</code>                                 | model/conditioning                           | 条件修饰          | 2  |
| [保存条件](/nodes/03/SaveConditioning.md)<br/><code>SaveConditioning</code>                                                         | model/conditioning                           | 输出落盘          | 2  |
| [应用 SeedVR2 条件](/nodes/03/SeedVR2Conditioning.md)<br/><code>SeedVR2Conditioning</code>                                          | model/conditioning                           | 条件编码          | 2  |
| [应用风格模型](/nodes/03/StyleModelApply.md) ★<br/><code>StyleModelApply</code>                                                       | model/conditioning                           | 条件修饰          | 5  |
| [T5Tokenizer设置](/nodes/03/T5TokenizerOptions.md)<br/><code>T5TokenizerOptions</code>                                            | model/conditioning                           | CLIP 处理       | 3  |
| [unCLIP条件](/nodes/03/unCLIPConditioning.md)<br/><code>unCLIPConditioning</code>                                                 | model/conditioning                           | 条件修饰          | 4  |
| [文本音频编码（AceStep）](/nodes/03/TextEncodeAceStepAudio.md)<br/><code>TextEncodeAceStepAudio</code>                                  | model/conditioning/ace                       | 条件编码          | 4  |
| [TextEncodeAceStepAudio1.5](/nodes/03/TextEncodeAceStepAudio1.5.md)<br/><code>TextEncodeAceStepAudio1.5</code>                  | model/conditioning/ace                       | 条件编码          | 15 |
| [ARVideoI2V](/nodes/03/ARVideoI2V.md)<br/><code>ARVideoI2V</code>                                                               | model/conditioning/autoregressive            | 图像编码          | 7  |
| [BerniniConditioning](/nodes/03/BerniniConditioning.md)<br/><code>BerniniConditioning</code>                                    | model/conditioning/bernini                   | 图像编码          | 11 |
| [TextEncodeBooguEdit](/nodes/03/TextEncodeBooguEdit.md)<br/><code>TextEncodeBooguEdit</code>                                    | model/conditioning/boogu                     | 条件编码          | 5  |
| [应用ControlNet（旧版）](/nodes/03/ControlNetApply.md) ★<br/><code>ControlNetApply</code>                                             | model/conditioning/controlnet                | 条件修饰          | 4  |
| [应用ControlNet（旧版高级）](/nodes/03/ControlNetApplyAdvanced.md) ★<br/><code>ControlNetApplyAdvanced</code>                           | model/conditioning/controlnet                | 条件修饰          | 8  |
| [应用ControlNet](/nodes/03/ControlNetApplySD3.md)<br/><code>ControlNetApplySD3</code>                                             | model/conditioning/controlnet                | 条件修饰          | 8  |
| [应用ControlNet（阿里妈妈局部重绘）](/nodes/03/ControlNetInpaintingAliMamaApply.md)<br/><code>ControlNetInpaintingAliMamaApply</code>       | model/conditioning/controlnet                | 条件修饰          | 9  |
| [设置UnionControlNet类型](/nodes/03/SetUnionControlNetType.md) ★<br/><code>SetUnionControlNetType</code>                            | model/conditioning/controlnet                | ControlNet 加载 | 2  |
| [图像到视频Latent（Cosmos）](/nodes/03/CosmosImageToVideoLatent.md)<br/><code>CosmosImageToVideoLatent</code>                          | model/conditioning/cosmos                    | 图像编码          | 7  |
| [图像到视频Latent（CosmosPredict2）](/nodes/03/CosmosPredict2ImageToVideoLatent.md)<br/><code>CosmosPredict2ImageToVideoLatent</code>  | model/conditioning/cosmos                    | 图像编码          | 7  |
| [ClipTextEncodeFlux](/nodes/03/CLIPTextEncodeFlux.md) ★<br/><code>CLIPTextEncodeFlux</code>                                     | model/conditioning/flux                      | 条件编码          | 4  |
| [Flux 布局提示词](/nodes/03/Flux3LayoutPrompt.md)<br/><code>Flux3LayoutPrompt</code>                                                 | model/conditioning/flux                      | 文本工具          | 2  |
| [Flux禁用指导](/nodes/03/FluxDisableGuidance.md)<br/><code>FluxDisableGuidance</code>                                               | model/conditioning/flux                      | 条件修饰          | 1  |
| [Flux引导](/nodes/03/FluxGuidance.md) ★<br/><code>FluxGuidance</code>                                                             | model/conditioning/flux                      | 条件修饰          | 2  |
| [图像缩放为FluxKontext](/nodes/03/FluxKontextImageScale.md)<br/><code>FluxKontextImageScale</code>                                   | model/conditioning/flux                      | 图像处理          | 1  |
| [FluxKontext多参考潜在方法](/nodes/03/FluxKontextMultiReferenceLatentMethod.md)<br/><code>FluxKontextMultiReferenceLatentMethod</code> | model/conditioning/flux                      | 条件修饰          | 2  |
| [GLIGEN文本框应用](/nodes/03/GLIGENTextBoxApply.md) ★<br/><code>GLIGENTextBoxApply</code>                                            | model/conditioning/gligen                    | 条件修饰          | 8  |
| [CLIP文本编码（HiDream）](/nodes/03/CLIPTextEncodeHiDream.md)<br/><code>CLIPTextEncodeHiDream</code>                                  | model/conditioning/hidream                   | 条件编码          | 5  |
| [HiDream-O1 参考图像](/nodes/03/HiDreamO1ReferenceImages.md)<br/><code>HiDreamO1ReferenceImages</code>                              | model/conditioning/hidream                   | 条件修饰          | 3  |
| [Hunyuan3Dv2条件](/nodes/03/Hunyuan3Dv2Conditioning.md)<br/><code>Hunyuan3Dv2Conditioning</code>                                  | model/conditioning/hunyuan 3d                | 条件编码          | 1  |
| [Hunyuan3Dv2条件多视角](/nodes/03/Hunyuan3Dv2ConditioningMultiView.md)<br/><code>Hunyuan3Dv2ConditioningMultiView</code>             | model/conditioning/hunyuan 3d                | 条件编码          | 4  |
| [ClipTextEncodeHunyuanDit](/nodes/03/CLIPTextEncodeHunyuanDiT.md)<br/><code>CLIPTextEncodeHunyuanDiT</code>                     | model/conditioning/hunyuan image             | 条件编码          | 3  |
| [图像到视频（Hunyuan）](/nodes/03/HunyuanImageToVideo.md)<br/><code>HunyuanImageToVideo</code>                                         | model/conditioning/hunyuan video             | 图像编码          | 8  |
| [HunyuanRefinerLatent](/nodes/03/HunyuanRefinerLatent.md)<br/><code>HunyuanRefinerLatent</code>                                 | model/conditioning/hunyuan video             | 条件修饰          | 4  |
| [图像到视频（Hunyuan Video 15 ）](/nodes/03/HunyuanVideo15ImageToVideo.md)<br/><code>HunyuanVideo15ImageToVideo</code>                 | model/conditioning/hunyuan video             | 图像编码          | 9  |
| [Hunyuan Video 15超分辨率](/nodes/03/HunyuanVideo15SuperResolution.md)<br/><code>HunyuanVideo15SuperResolution</code>               | model/conditioning/hunyuan video             | 图像编码          | 7  |
| [文本编码（Hunyuan视频_图像到视频）](/nodes/03/TextEncodeHunyuanVideo_ImageToVideo.md)<br/><code>TextEncodeHunyuanVideo_ImageToVideo</code>  | model/conditioning/hunyuan video             | 条件编码          | 4  |
| [InstructPixToPix条件](/nodes/03/InstructPixToPixConditioning.md)<br/><code>InstructPixToPixConditioning</code>                   | model/conditioning/instructpix2pix           | 图像编码          | 4  |
| [TextEncodeJoyImageEdit](/nodes/03/TextEncodeJoyImageEdit.md)<br/><code>TextEncodeJoyImageEdit</code>                           | model/conditioning/joyimage                  | 条件编码          | 4  |
| [CLIP文本编码（Kandinsky5）](/nodes/03/CLIPTextEncodeKandinsky5.md)<br/><code>CLIPTextEncodeKandinsky5</code>                         | model/conditioning/kandinsky                 | 条件编码          | 3  |
| [图像到视频（Kandinsky5）](/nodes/03/Kandinsky5ImageToVideo.md)<br/><code>Kandinsky5ImageToVideo</code>                                | model/conditioning/kandinsky                 | 图像编码          | 8  |
| [Lotus条件](/nodes/03/LotusConditioning.md)<br/><code>LotusConditioning</code>                                                    | model/conditioning/lotus                     | 条件编码          | 0  |
| [获取 IC-LoRA 参数](/nodes/03/GetICLoRAParameters.md)<br/><code>GetICLoRAParameters</code>                                          | model/conditioning/ltxv                      | 功能节点          | 1  |
| [LTXV 添加生成的关键帧](/nodes/03/LTXVAddGeneratedKeyframes.md)<br/><code>LTXVAddGeneratedKeyframes</code>                              | model/conditioning/ltxv                      | 条件修饰          | 7  |
| [LTXV添加指导](/nodes/03/LTXVAddGuide.md)<br/><code>LTXVAddGuide</code>                                                             | model/conditioning/ltxv                      | 条件修饰          | 9  |
| [LTXV 添加潜空间引导](/nodes/03/LTXVAddLatentGuide.md)<br/><code>LTXVAddLatentGuide</code>                                             | model/conditioning/ltxv                      | 条件修饰          | 8  |
| [LTXV条件](/nodes/03/LTXVConditioning.md)<br/><code>LTXVConditioning</code>                                                       | model/conditioning/ltxv                      | 条件修饰          | 3  |
| [LTXV裁剪指导](/nodes/03/LTXVCropGuides.md)<br/><code>LTXVCropGuides</code>                                                         | model/conditioning/ltxv                      | 条件修饰          | 3  |
| [LTXV 时长预测器](/nodes/03/LTXVDurationPredictor.md)<br/><code>LTXVDurationPredictor</code>                                         | model/conditioning/ltxv                      | 数值读取          | 6  |
| [LTXV 将生成的关键帧转为引导](/nodes/03/LTXVGeneratedKeyframesToGuides.md)<br/><code>LTXVGeneratedKeyframesToGuides</code>                 | model/conditioning/ltxv                      | 条件修饰          | 7  |
| [图像到视频（LTXV）](/nodes/03/LTXVImgToVideo.md)<br/><code>LTXVImgToVideo</code>                                                      | model/conditioning/ltxv                      | 图像编码          | 9  |
| [LTXV图像转视频（原地）](/nodes/03/LTXVImgToVideoInplace.md)<br/><code>LTXVImgToVideoInplace</code>                                      | model/conditioning/ltxv                      | 图像编码          | 5  |
| [LTXV 参考音频（ID-LoRA）](/nodes/03/LTXVReferenceAudio.md)<br/><code>LTXVReferenceAudio</code>                                       | model/conditioning/ltxv                      | 模型补丁          | 8  |
| [LTXV 分离生成的关键帧](/nodes/03/LTXVSeparateGeneratedKeyframes.md)<br/><code>LTXVSeparateGeneratedKeyframes</code>                    | model/conditioning/ltxv                      | 条件修饰          | 4  |
| [CLIP文本编码（Lumina2）](/nodes/03/CLIPTextEncodeLumina2.md)<br/><code>CLIPTextEncodeLumina2</code>                                  | model/conditioning/lumina                    | 条件编码          | 3  |
| [TextEncodeMageFlowEdit](/nodes/03/TextEncodeMageFlowEdit.md)<br/><code>TextEncodeMageFlowEdit</code>                           | model/conditioning/mage                      | 条件编码          | 8  |
| [Text Encode Ming Image Edit](/nodes/03/TextEncodeMingImageEdit.md)<br/><code>TextEncodeMingImageEdit</code>                    | model/conditioning/ming image                | 条件编码          | 4  |
| [为 MiniMax H3 添加引导](/nodes/03/MiniMaxH3AddGuide.md)<br/><code>MiniMaxH3AddGuide</code>                                          | model/conditioning/minimax                   | 条件修饰          | 7  |
| [MiniMax H3 图像转视频](/nodes/03/MiniMaxH3ImageToVideo.md)<br/><code>MiniMaxH3ImageToVideo</code>                                   | model/conditioning/minimax                   | 图像编码          | 8  |
| [MiniMax H3 参考转视频](/nodes/03/MiniMaxH3ReferenceToVideo.md)<br/><code>MiniMaxH3ReferenceToVideo</code>                           | model/conditioning/minimax                   | 条件编码          | 12 |
| [MiniMax Music3 文本编码](/nodes/03/MiniMaxMusic3TextEncode.md)<br/><code>MiniMaxMusic3TextEncode</code>                            | model/conditioning/minimax music             | 条件编码          | 7  |
| [MOSS 布局提示词](/nodes/03/MOSSImageLayoutPrompt.md)<br/><code>MOSSImageLayoutPrompt</code>                                         | model/conditioning/moss_image                | 文本工具          | 5  |
| [PhotoMaker编码](/nodes/03/PhotoMakerEncode.md) ★<br/><code>PhotoMakerEncode</code>                                               | model/conditioning/photomaker                | 条件编码          | 4  |
| [CLIP文本编码（PixArtAlpha）](/nodes/03/CLIPTextEncodePixArtAlpha.md)<br/><code>CLIPTextEncodePixArtAlpha</code>                      | model/conditioning/pixart                    | 条件编码          | 4  |
| [QwenImage21Cache](/nodes/03/QwenImage21Cache.md)<br/><code>QwenImage21Cache</code>                                             | model/conditioning/qwen image                | 模型补丁          | 3  |
| [TextEncodeQwenImage21](/nodes/03/TextEncodeQwenImage21.md)<br/><code>TextEncodeQwenImage21</code>                              | model/conditioning/qwen image                | 条件编码          | 6  |
| [文本编码（QwenImageEdit）](/nodes/03/TextEncodeQwenImageEdit.md)<br/><code>TextEncodeQwenImageEdit</code>                            | model/conditioning/qwen image                | 条件编码          | 4  |
| [文本编码（QwenImageEditPlus）](/nodes/03/TextEncodeQwenImageEditPlus.md)<br/><code>TextEncodeQwenImageEditPlus</code>                | model/conditioning/qwen image                | 条件编码          | 6  |
| [StableAudio条件](/nodes/03/ConditioningStableAudio.md)<br/><code>ConditioningStableAudio</code>                                  | model/conditioning/stable audio              | 条件修饰          | 4  |
| [Stable Cascade_B阶段_条件](/nodes/03/StableCascade_StageB_Conditioning.md)<br/><code>StableCascade_StageB_Conditioning</code>      | model/conditioning/stable cascade            | 条件修饰          | 2  |
| [CLIP文本编码（SD3）](/nodes/03/CLIPTextEncodeSD3.md) ★<br/><code>CLIPTextEncodeSD3</code>                                            | model/conditioning/stable diffusion          | 条件编码          | 5  |
| [CLIP文本编码（SDXL）](/nodes/03/CLIPTextEncodeSDXL.md) ★<br/><code>CLIPTextEncodeSDXL</code>                                         | model/conditioning/stable diffusion          | 条件编码          | 9  |
| [CLIP文本编码（SDXLRefiner）](/nodes/03/CLIPTextEncodeSDXLRefiner.md) ★<br/><code>CLIPTextEncodeSDXLRefiner</code>                    | model/conditioning/stable diffusion          | 条件编码          | 5  |
| [SD_4X放大条件](/nodes/03/SD_4XUpscale_Conditioning.md)<br/><code>SD_4XUpscale_Conditioning</code>                                  | model/conditioning/stable diffusion upscaler | 图像编码          | 5  |
| [SVD_img2vid条件](/nodes/03/SVD_img2vid_Conditioning.md)<br/><code>SVD_img2vid_Conditioning</code>                                | model/conditioning/stable video              | 图像编码          | 9  |
| [SV3D条件](/nodes/03/SV3D_Conditioning.md)<br/><code>SV3D_Conditioning</code>                                                     | model/conditioning/stable video 3d           | 图像编码          | 7  |
| [StableZero123条件](/nodes/03/StableZero123_Conditioning.md)<br/><code>StableZero123_Conditioning</code>                          | model/conditioning/stable zero123            | 图像编码          | 8  |
| [StableZero123条件_批处理](/nodes/03/StableZero123_Conditioning_Batched.md)<br/><code>StableZero123_Conditioning_Batched</code>      | model/conditioning/stable zero123            | 图像编码          | 10 |
| [条件平均](/nodes/03/ConditioningAverage.md) ★<br/><code>ConditioningAverage</code>                                                 | model/conditioning/transform                 | 条件修饰          | 3  |
| [条件合并](/nodes/03/ConditioningCombine.md) ★<br/><code>ConditioningCombine</code>                                                 | model/conditioning/transform                 | 条件修饰          | 2  |
| [条件连接](/nodes/03/ConditioningConcat.md) ★<br/><code>ConditioningConcat</code>                                                   | model/conditioning/transform                 | 条件修饰          | 2  |
| [ConditioningMultiply](/nodes/03/ConditioningMultiply.md)<br/><code>ConditioningMultiply</code>                                 | model/conditioning/transform                 | 条件修饰          | 2  |
| [条件采样区域](/nodes/03/ConditioningSetArea.md) ★<br/><code>ConditioningSetArea</code>                                               | model/conditioning/transform                 | 条件修饰          | 6  |
| [条件采样区域（系数）](/nodes/03/ConditioningSetAreaPercentage.md)<br/><code>ConditioningSetAreaPercentage</code>                         | model/conditioning/transform                 | 条件修饰          | 6  |
| [调节设置区域百分比视频](/nodes/03/ConditioningSetAreaPercentageVideo.md)<br/><code>ConditioningSetAreaPercentageVideo</code>              | model/conditioning/transform                 | 条件修饰          | 8  |
| [条件采样区域强度](/nodes/03/ConditioningSetAreaStrength.md)<br/><code>ConditioningSetAreaStrength</code>                               | model/conditioning/transform                 | 条件修饰          | 2  |
| [条件遮罩](/nodes/03/ConditioningSetMask.md) ★<br/><code>ConditioningSetMask</code>                                                 | model/conditioning/transform                 | 条件修饰          | 4  |
| [设置条件时间](/nodes/03/ConditioningSetTimestepRange.md) ★<br/><code>ConditioningSetTimestepRange</code>                             | model/conditioning/transform                 | 条件修饰          | 3  |
| [条件零化](/nodes/03/ConditioningZeroOut.md)<br/><code>ConditioningZeroOut</code>                                                   | model/conditioning/transform                 | 条件修饰          | 1  |
| [Pixal3DConditioning](/nodes/03/Pixal3DConditioning.md)<br/><code>Pixal3DConditioning</code>                                    | model/conditioning/trellis                   | 条件编码          | 3  |
| [Pixal3D 多视角条件控制](/nodes/03/Pixal3DMultiViewConditioning.md)<br/><code>Pixal3DMultiViewConditioning</code>                      | model/conditioning/trellis                   | 条件编码          | 6  |
| [Trellis2Conditioning](/nodes/03/Trellis2Conditioning.md)<br/><code>Trellis2Conditioning</code>                                 | model/conditioning/trellis                   | 条件编码          | 2  |
| [Trellis2ShapeStage](/nodes/03/Trellis2ShapeStage.md)<br/><code>Trellis2ShapeStage</code>                                       | model/conditioning/trellis                   | 条件修饰          | 3  |
| [Trellis2TextureStage](/nodes/03/Trellis2TextureStage.md)<br/><code>Trellis2TextureStage</code>                                 | model/conditioning/trellis                   | 条件修饰          | 3  |
| [Trellis2 上采样阶段](/nodes/03/Trellis2UpsampleStage.md)<br/><code>Trellis2UpsampleStage</code>                                     | model/conditioning/trellis                   | 条件修饰          | 5  |
| [TripoSplat 条件编码](/nodes/03/TripoSplatConditioning.md)<br/><code>TripoSplatConditioning</code>                                  | model/conditioning/triposplat                | 图像编码          | 3  |
| [TripoSplat 预处理图像](/nodes/03/TripoSplatPreprocessImage.md)<br/><code>TripoSplatPreprocessImage</code>                           | model/conditioning/triposplat                | 图像处理          | 4  |
| [VOIDInpaintConditioning](/nodes/03/VOIDInpaintConditioning.md)<br/><code>VOIDInpaintConditioning</code>                        | model/conditioning/void                      | 条件修饰          | 9  |
| [Wan22图像转视频潜变量](/nodes/03/Wan22ImageToVideoLatent.md)<br/><code>Wan22ImageToVideoLatent</code>                                  | model/conditioning/wan                       | 图像编码          | 6  |
| [Wan首尾帧视频](/nodes/03/WanFirstLastFrameToVideo.md)<br/><code>WanFirstLastFrameToVideo</code>                                     | model/conditioning/wan                       | 图像编码          | 11 |
| [图像到视频（Wan）](/nodes/03/WanImageToVideo.md)<br/><code>WanImageToVideo</code>                                                     | model/conditioning/wan                       | 图像编码          | 10 |
| [WanAnimate2Cache](/nodes/03/WanAnimate2Cache.md)<br/><code>WanAnimate2Cache</code>                                             | model/conditioning/wan/animate               | 模型补丁          | 3  |
| [WanAnimate2ToVideo](/nodes/03/WanAnimate2ToVideo.md)<br/><code>WanAnimate2ToVideo</code>                                       | model/conditioning/wan/animate               | 图像编码          | 18 |
| [Wan动画转视频](/nodes/03/WanAnimateToVideo.md)<br/><code>WanAnimateToVideo</code>                                                   | model/conditioning/wan/animate               | 条件修饰          | 16 |
| [Wan相机嵌入](/nodes/03/WanCameraEmbedding.md)<br/><code>WanCameraEmbedding</code>                                                  | model/conditioning/wan/camera                | 数值读取          | 9  |
| [万相机图像转视频](/nodes/03/WanCameraImageToVideo.md)<br/><code>WanCameraImageToVideo</code>                                           | model/conditioning/wan/camera                | 图像编码          | 10 |
| [WanDancerEncodeAudio](/nodes/03/WanDancerEncodeAudio.md)<br/><code>WanDancerEncodeAudio</code>                                 | model/conditioning/wan/dancer                | 文本工具          | 3  |
| [WanDancerVideo](/nodes/03/WanDancerVideo.md)<br/><code>WanDancerVideo</code>                                                   | model/conditioning/wan/dancer                | 条件修饰          | 11 |
| [Wan22FunControl视频](/nodes/03/Wan22FunControlToVideo.md)<br/><code>Wan22FunControlToVideo</code>                                | model/conditioning/wan/fun control           | 图像编码          | 9  |
| [WanFunControl视频](/nodes/03/WanFunControlToVideo.md)<br/><code>WanFunControlToVideo</code>                                      | model/conditioning/wan/fun control           | 图像编码          | 10 |
| [WanFunInpaint视频](/nodes/03/WanFunInpaintToVideo.md)<br/><code>WanFunInpaintToVideo</code>                                      | model/conditioning/wan/fun inpaint           | 图像编码          | 10 |
| [万虎魔图像转视频](/nodes/03/WanHuMoImageToVideo.md)<br/><code>WanHuMoImageToVideo</code>                                               | model/conditioning/wan/humo                  | 图像编码          | 9  |
| [WanInfiniteTalkToVideo](/nodes/03/WanInfiniteTalkToVideo.md)<br/><code>WanInfiniteTalkToVideo</code>                           | model/conditioning/wan/infinite talk         | 图像编码          | 15 |
| [生成轨道](/nodes/03/GenerateTracks.md)<br/><code>GenerateTracks</code>                                                             | model/conditioning/wan/move                  | 跟踪轨迹          | 14 |
| [WanMove合并轨道](/nodes/03/WanMoveConcatTrack.md)<br/><code>WanMoveConcatTrack</code>                                              | model/conditioning/wan/move                  | 跟踪轨迹          | 2  |
| [WanMove坐标到轨道](/nodes/03/WanMoveTracksFromCoords.md)<br/><code>WanMoveTracksFromCoords</code>                                   | model/conditioning/wan/move                  | 跟踪轨迹          | 2  |
| [WanMove轨道到视频](/nodes/03/WanMoveTrackToVideo.md)<br/><code>WanMoveTrackToVideo</code>                                           | model/conditioning/wan/move                  | 图像编码          | 11 |
| [WanMove预览轨道](/nodes/03/WanMoveVisualizeTracks.md)<br/><code>WanMoveVisualizeTracks</code>                                      | model/conditioning/wan/move                  | 图像处理          | 6  |
| [WanTrack视频](/nodes/03/WanTrackToVideo.md)<br/><code>WanTrackToVideo</code>                                                     | model/conditioning/wan/move                  | 图像编码          | 12 |
| [WanPhantom主体转视频](/nodes/03/WanPhantomSubjectToVideo.md)<br/><code>WanPhantomSubjectToVideo</code>                              | model/conditioning/wan/phantom subject       | 图像编码          | 8  |
| [创建 SCAIL-2 彩色掩码](/nodes/03/SCAIL2ColoredMask.md)<br/><code>SCAIL2ColoredMask</code>                                            | model/conditioning/wan/scail                 | 图像处理          | 5  |
| [WanSCAILToVideo](/nodes/03/WanSCAILToVideo.md)<br/><code>WanSCAILToVideo</code>                                                | model/conditioning/wan/scail                 | 图像编码          | 19 |
| [图像到视频（WanSound）](/nodes/03/WanSoundImageToVideo.md)<br/><code>WanSoundImageToVideo</code>                                      | model/conditioning/wan/sound                 | 图像编码          | 11 |
| [图像到视频扩展（WanSound）](/nodes/03/WanSoundImageToVideoExtend.md)<br/><code>WanSoundImageToVideoExtend</code>                        | model/conditioning/wan/sound                 | 图像编码          | 8  |
| [WanVace视频](/nodes/03/WanVaceToVideo.md)<br/><code>WanVaceToVideo</code>                                                        | model/conditioning/wan/vace                  | 条件修饰          | 11 |
| [SheetSage2 音频转 ABC](/nodes/03/SheetSage2AudioToABC.md)<br/><code>SheetSage2AudioToABC</code>                                   | model/conditioning/yue2                      | 文本工具          | 3  |
| [YuE2 生成 ABC](/nodes/03/YuE2GenerateABC.md)<br/><code>YuE2GenerateABC</code>                                                    | model/conditioning/yue2                      | 文本工具          | 11 |
| [YuE2 生成音乐](/nodes/03/YuE2GenerateMusic.md)<br/><code>YuE2GenerateMusic</code>                                                  | model/conditioning/yue2                      | 条件编码          | 12 |
| [TextEncodeZImageOmni](/nodes/03/TextEncodeZImageOmni.md)<br/><code>TextEncodeZImageOmni</code>                                 | model/conditioning/z-image                   | 条件编码          | 8  |

## 04 潜空间

| 节点                                                                                                                                        | 分类                               | 角色    | 参数 |
| ----------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------- | ----- | -- |
| [获取潜空间尺寸](/nodes/04/GetLatentSize.md)<br/><code>GetLatentSize</code>                                                                      | latent                           | 数值读取  | 1  |
| [空Latent音频](/nodes/04/EmptyLatentAudio.md)<br/><code>EmptyLatentAudio</code>                                                              | model/latent                     | 潜空间创建 | 2  |
| [空Latent图像](/nodes/04/EmptyLatentImage.md) ★<br/><code>EmptyLatentImage</code>                                                            | model/latent                     | 潜空间创建 | 3  |
| [获取音频潜空间尺寸](/nodes/04/GetAudioLatentSize.md)<br/><code>GetAudioLatentSize</code>                                                          | model/latent                     | 数值读取  | 1  |
| [合成Latent](/nodes/04/LatentComposite.md) ★<br/><code>LatentComposite</code>                                                               | model/latent                     | 潜空间处理 | 5  |
| [合成Latent遮罩](/nodes/04/LatentCompositeMasked.md) ★<br/><code>LatentCompositeMasked</code>                                                 | model/latent                     | 潜空间处理 | 6  |
| [缩放Latent](/nodes/04/LatentUpscale.md) ★<br/><code>LatentUpscale</code>                                                                   | model/latent                     | 潜空间处理 | 5  |
| [缩放Latent（比例）](/nodes/04/LatentUpscaleBy.md) ★<br/><code>LatentUpscaleBy</code>                                                           | model/latent                     | 潜空间处理 | 3  |
| [加载Latent](/nodes/04/LoadLatent.md) ★<br/><code>LoadLatent</code>                                                                         | model/latent                     | 潜空间创建 | 1  |
| [保存Latent](/nodes/04/SaveLatent.md) ★<br/><code>SaveLatent</code>                                                                         | model/latent                     | 输出落盘  | 2  |
| [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask.md) ★<br/><code>SetLatentNoiseMask</code>                                                     | model/latent                     | 潜空间处理 | 2  |
| [修剪视频Latent](/nodes/04/TrimVideoLatent.md)<br/><code>TrimVideoLatent</code>                                                               | model/latent                     | 潜空间处理 | 2  |
| [VAE解码](/nodes/04/VAEDecode.md) ★<br/><code>VAEDecode</code>                                                                              | model/latent                     | 潜空间解码 | 2  |
| [VAE解码（音频）](/nodes/04/VAEDecodeAudio.md)<br/><code>VAEDecodeAudio</code>                                                                  | model/latent                     | 音频处理  | 2  |
| [VAE解码音频（分块）](/nodes/04/VAEDecodeAudioTiled.md)<br/><code>VAEDecodeAudioTiled</code>                                                      | model/latent                     | 音频处理  | 4  |
| [VAE解码（分块）](/nodes/04/VAEDecodeTiled.md) ★<br/><code>VAEDecodeTiled</code>                                                                | model/latent                     | 潜空间解码 | 6  |
| [VAE编码](/nodes/04/VAEEncode.md) ★<br/><code>VAEEncode</code>                                                                              | model/latent                     | 图像编码  | 2  |
| [VAE编码（音频）](/nodes/04/VAEEncodeAudio.md)<br/><code>VAEEncodeAudio</code>                                                                  | model/latent                     | 潜空间创建 | 2  |
| [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint.md) ★<br/><code>VAEEncodeForInpaint</code>                                                    | model/latent                     | 潜空间创建 | 4  |
| [VAE编码（分块）](/nodes/04/VAEEncodeTiled.md)<br/><code>VAEEncodeTiled</code>                                                                  | model/latent                     | 图像编码  | 6  |
| [EmptyAceStep1.5LatentAudio](/nodes/04/EmptyAceStep1.5LatentAudio.md)<br/><code>EmptyAceStep1.5LatentAudio</code>                         | model/latent/ace                 | 潜空间创建 | 2  |
| [空Latent音频（AceStep）](/nodes/04/EmptyAceStepLatentAudio.md)<br/><code>EmptyAceStepLatentAudio</code>                                       | model/latent/ace                 | 潜空间创建 | 2  |
| [Latent相加](/nodes/04/LatentAdd.md) ★<br/><code>LatentAdd</code>                                                                           | model/latent/advanced            | 潜空间处理 | 2  |
| [Latent批处理随机种行为](/nodes/04/LatentBatchSeedBehavior.md)<br/><code>LatentBatchSeedBehavior</code>                                           | model/latent/advanced            | 潜空间处理 | 2  |
| [潜在空间拼接](/nodes/04/LatentConcat.md)<br/><code>LatentConcat</code>                                                                         | model/latent/advanced            | 潜空间处理 | 3  |
| [潜在空间切割](/nodes/04/LatentCut.md)<br/><code>LatentCut</code>                                                                               | model/latent/advanced            | 潜空间处理 | 4  |
| [Latent切割](/nodes/04/LatentCutToBatch.md)<br/><code>LatentCutToBatch</code>                                                               | model/latent/advanced            | 潜空间处理 | 3  |
| [Latent插值](/nodes/04/LatentInterpolate.md) ★<br/><code>LatentInterpolate</code>                                                           | model/latent/advanced            | 潜空间处理 | 3  |
| [Latent相乘](/nodes/04/LatentMultiply.md) ★<br/><code>LatentMultiply</code>                                                                 | model/latent/advanced            | 潜空间处理 | 2  |
| [Latent相减](/nodes/04/LatentSubtract.md) ★<br/><code>LatentSubtract</code>                                                                 | model/latent/advanced            | 潜空间处理 | 2  |
| [Latent应用操作](/nodes/04/LatentApplyOperation.md)<br/><code>LatentApplyOperation</code>                                                     | model/latent/advanced/operations | 潜空间处理 | 2  |
| [Latent应用操作CFG](/nodes/04/LatentApplyOperationCFG.md)<br/><code>LatentApplyOperationCFG</code>                                            | model/latent/advanced/operations | 模型补丁  | 4  |
| [Latent Operation Blend](/nodes/04/LatentOperationBlend.md)<br/><code>LatentOperationBlend</code>                                         | model/latent/advanced/operations | 功能节点  | 2  |
| [Latent操作锐化](/nodes/04/LatentOperationSharpen.md)<br/><code>LatentOperationSharpen</code>                                                 | model/latent/advanced/operations | 功能节点  | 3  |
| [Latent操作色调映射Reinhard](/nodes/04/LatentOperationTonemapReinhard.md)<br/><code>LatentOperationTonemapReinhard</code>                       | model/latent/advanced/operations | 功能节点  | 1  |
| [EmptyARVideoLatent](/nodes/04/EmptyARVideoLatent.md)<br/><code>EmptyARVideoLatent</code>                                                 | model/latent/autoregressive      | 潜空间创建 | 4  |
| [批量latent](/nodes/04/BatchLatentsNode.md)<br/><code>BatchLatentsNode</code>                                                               | model/latent/batch               | 潜空间创建 | 1  |
| [组合Latent批次](/nodes/04/LatentBatch.md) ★<br/><code>LatentBatch</code>                                                                     | model/latent/batch               | 潜空间处理 | 2  |
| [从批次获取Latent](/nodes/04/LatentFromBatch.md) ★<br/><code>LatentFromBatch</code>                                                            | model/latent/batch               | 潜空间处理 | 3  |
| [重设Latent批次](/nodes/04/RebatchLatents.md)<br/><code>RebatchLatents</code>                                                                 | model/latent/batch               | 潜空间处理 | 2  |
| [复制Latent批次](/nodes/04/RepeatLatentBatch.md) ★<br/><code>RepeatLatentBatch</code>                                                         | model/latent/batch               | 潜空间处理 | 2  |
| [替换视频Latent](/nodes/04/ReplaceVideoLatentFrames.md)<br/><code>ReplaceVideoLatentFrames</code>                                             | model/latent/batch               | 潜空间处理 | 3  |
| [空Latent图像（ChromaRadiance）](/nodes/04/EmptyChromaRadianceLatentImage.md)<br/><code>EmptyChromaRadianceLatentImage</code>                  | model/latent/chroma radiance     | 潜空间创建 | 3  |
| [空Latent视频（Cosmos）](/nodes/04/EmptyCosmosLatentVideo.md)<br/><code>EmptyCosmosLatentVideo</code>                                          | model/latent/cosmos              | 潜空间创建 | 4  |
| [空Latent图像（Flux2）](/nodes/04/EmptyFlux2LatentImage.md) ★<br/><code>EmptyFlux2LatentImage</code>                                           | model/latent/flux                | 潜空间创建 | 3  |
| [空 HiDream-O1 潜空间图像](/nodes/04/EmptyHiDreamO1LatentImage.md)<br/><code>EmptyHiDreamO1LatentImage</code>                                   | model/latent/hidream             | 潜空间创建 | 3  |
| [空Latent图像（Hunyuan3Dv2）](/nodes/04/EmptyLatentHunyuan3Dv2.md)<br/><code>EmptyLatentHunyuan3Dv2</code>                                     | model/latent/hunyuan 3d          | 潜空间创建 | 2  |
| [VAE解码（Hunyuan3D）](/nodes/04/VAEDecodeHunyuan3D.md)<br/><code>VAEDecodeHunyuan3D</code>                                                   | model/latent/hunyuan 3d          | 体素    | 4  |
| [空Latent图像（Hunyuan）](/nodes/04/EmptyHunyuanImageLatent.md)<br/><code>EmptyHunyuanImageLatent</code>                                       | model/latent/hunyuan image       | 潜空间创建 | 3  |
| [空Latent视频（Hunyuan）](/nodes/04/EmptyHunyuanLatentVideo.md)<br/><code>EmptyHunyuanLatentVideo</code>                                       | model/latent/hunyuan video       | 潜空间创建 | 4  |
| [空Latent视频（Hunyuan1.5）](/nodes/04/EmptyHunyuanVideo15Latent.md)<br/><code>EmptyHunyuanVideo15Latent</code>                                | model/latent/hunyuan video       | 潜空间创建 | 4  |
| [Hunyuan Video 15 Latent 使用模型放大](/nodes/04/HunyuanVideo15LatentUpscaleWithModel.md)<br/><code>HunyuanVideo15LatentUpscaleWithModel</code> | model/latent/hunyuan video       | 潜空间处理 | 6  |
| [空Latent视频（LTXV）](/nodes/04/EmptyLTXVLatentVideo.md)<br/><code>EmptyLTXVLatentVideo</code>                                                | model/latent/ltxv                | 潜空间创建 | 4  |
| [LTXV音频VAE解码](/nodes/04/LTXVAudioVAEDecode.md)<br/><code>LTXVAudioVAEDecode</code>                                                        | model/latent/ltxv                | 音频处理  | 2  |
| [LTXV音频VAE编码](/nodes/04/LTXVAudioVAEEncode.md)<br/><code>LTXVAudioVAEEncode</code>                                                        | model/latent/ltxv                | 潜空间创建 | 2  |
| [拼接 AV 潜空间](/nodes/04/LTXVConcatAVLatent.md)<br/><code>LTXVConcatAVLatent</code>                                                          | model/latent/ltxv                | 潜空间处理 | 2  |
| [LTXV 空音频潜空间](/nodes/04/LTXVEmptyLatentAudio.md)<br/><code>LTXVEmptyLatentAudio</code>                                                    | model/latent/ltxv                | 潜空间创建 | 4  |
| [LTXV 冻结潜空间](/nodes/04/LTXVFreezeLatent.md)<br/><code>LTXVFreezeLatent</code>                                                             | model/latent/ltxv                | 潜空间处理 | 1  |
| [LTXV潜空间上采样器](/nodes/04/LTXVLatentUpsampler.md)<br/><code>LTXVLatentUpsampler</code>                                                      | model/latent/ltxv                | 潜空间处理 | 3  |
| [分离 AV 潜空间](/nodes/04/LTXVSeparateAVLatent.md)<br/><code>LTXVSeparateAVLatent</code>                                                      | model/latent/ltxv                | 潜空间处理 | 1  |
| [空 MiniMax H3 AV 潜空间](/nodes/04/EmptyMiniMaxH3LatentAV.md)<br/><code>EmptyMiniMaxH3LatentAV</code>                                        | model/latent/minimax             | 潜空间创建 | 3  |
| [空 MiniMax Music3 潜空间音频](/nodes/04/EmptyMiniMaxMusic3LatentAudio.md)<br/><code>EmptyMiniMaxMusic3LatentAudio</code>                       | model/latent/minimax music       | 潜空间创建 | 2  |
| [空Latent视频（Mochi）](/nodes/04/EmptyMochiLatentVideo.md)<br/><code>EmptyMochiLatentVideo</code>                                             | model/latent/mochi               | 潜空间创建 | 4  |
| [空Latent图像（QwenImageLayerd）](/nodes/04/EmptyQwenImageLayeredLatentImage.md)<br/><code>EmptyQwenImageLayeredLatentImage</code>             | model/latent/qwen                | 潜空间创建 | 4  |
| [分割 SeedVR2 latent](/nodes/04/SeedVR2TemporalChunk.md)<br/><code>SeedVR2TemporalChunk</code>                                              | model/latent/seedvr              | 潜空间处理 | 3  |
| [合并 SeedVR2 latent](/nodes/04/SeedVR2TemporalMerge.md)<br/><code>SeedVR2TemporalMerge</code>                                              | model/latent/seedvr              | 潜空间处理 | 2  |
| [空Latent图像（Stable Cascade）](/nodes/04/StableCascade_EmptyLatentImage.md)<br/><code>StableCascade_EmptyLatentImage</code>                  | model/latent/stable cascade      | 潜空间创建 | 4  |
| [Stable Cascade_C阶段_VAE编码](/nodes/04/StableCascade_StageC_VAEEncode.md)<br/><code>StableCascade_StageC_VAEEncode</code>                   | model/latent/stable cascade      | 图像编码  | 3  |
| [空Latent图像（SD3）](/nodes/04/EmptySD3LatentImage.md) ★<br/><code>EmptySD3LatentImage</code>                                                 | model/latent/stable diffusion    | 潜空间创建 | 3  |
| [裁剪Latent](/nodes/04/LatentCrop.md) ★<br/><code>LatentCrop</code>                                                                         | model/latent/transform           | 潜空间处理 | 5  |
| [翻转Latent](/nodes/04/LatentFlip.md) ★<br/><code>LatentFlip</code>                                                                         | model/latent/transform           | 潜空间处理 | 2  |
| [旋转Latent](/nodes/04/LatentRotate.md) ★<br/><code>LatentRotate</code>                                                                     | model/latent/transform           | 潜空间处理 | 2  |
| [EmptyTrellis2LatentStructure](/nodes/04/EmptyTrellis2LatentStructure.md)<br/><code>EmptyTrellis2LatentStructure</code>                   | model/latent/trellis             | 潜空间创建 | 1  |
| [VaeDecodeShapeTrellis](/nodes/04/VaeDecodeShapeTrellis.md)<br/><code>VaeDecodeShapeTrellis</code>                                        | model/latent/trellis             | 3D 网格 | 2  |
| [VaeDecodeStructureTrellis2](/nodes/04/VaeDecodeStructureTrellis2.md)<br/><code>VaeDecodeStructureTrellis2</code>                         | model/latent/trellis             | 体素    | 3  |
| [VaeDecodeTextureTrellis](/nodes/04/VaeDecodeTextureTrellis.md)<br/><code>VaeDecodeTextureTrellis</code>                                  | model/latent/trellis             | 体素    | 3  |
| [TripoSplat 采样预览](/nodes/04/TripoSplatSamplingPreview.md)<br/><code>TripoSplatSamplingPreview</code>                                      | model/latent/triposplat          | 模型补丁  | 7  |
| [TripoSplat 解码](/nodes/04/VAEDecodeTripoSplat.md)<br/><code>VAEDecodeTripoSplat</code>                                                    | model/latent/triposplat          | 高斯泼溅  | 4  |
| [VOIDWarpedNoise](/nodes/04/VOIDWarpedNoise.md)<br/><code>VOIDWarpedNoise</code>                                                          | model/latent/void                | 图像编码  | 6  |
| [VOIDWarpedNoiseSource](/nodes/04/VOIDWarpedNoiseSource.md)<br/><code>VOIDWarpedNoiseSource</code>                                        | model/latent/void                | 噪声源   | 1  |
| [空 YuE2 潜空间音频](/nodes/04/EmptyYuE2LatentAudio.md)<br/><code>EmptyYuE2LatentAudio</code>                                                   | model/latent/yue2                | 潜空间创建 | 2  |

## 05 图像处理

| 节点                                                                                                                 | 分类                        | 角色    | 参数 |
| ------------------------------------------------------------------------------------------------------------------ | ------------------------- | ----- | -- |
| [AddLayer](/nodes/05/AddLayer.md)<br/><code>AddLayer</code>                                                        | image                     | 图层组   | 14 |
| [空图像](/nodes/05/EmptyImage.md)<br/><code>EmptyImage</code>                                                         | image                     | 图像处理  | 4  |
| [获取图像尺寸](/nodes/05/GetImageSize.md) ★<br/><code>GetImageSize</code>                                                | image                     | 数值读取  | 1  |
| [图像对比](/nodes/05/ImageCompare.md)<br/><code>ImageCompare</code>                                                    | image                     | 输出落盘  | 3  |
| [创建分层图像](/nodes/05/ImageCompositor.md)<br/><code>ImageCompositor</code>                                            | image                     | 输出落盘  | 2  |
| [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md)<br/><code>LayersFromBoundingBoxes</code>           | image                     | 图层组   | 7  |
| [加载图像](/nodes/05/LoadImage.md) ★<br/><code>LoadImage</code>                                                        | image                     | 图像处理  | 1  |
| [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md)<br/><code>LoadImageDataSetFromFolder</code>                     | image                     | 图像处理  | 1  |
| [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) ★<br/><code>LoadImageMask</code>                                          | image                     | 遮罩处理  | 2  |
| [加载图像（来自输出）](/nodes/05/LoadImageOutput.md)<br/><code>LoadImageOutput</code>                                        | image                     | 图像处理  | 1  |
| [加载图像和文本数据集](/nodes/05/LoadImageTextDataSetFromFolder.md)<br/><code>LoadImageTextDataSetFromFolder</code>          | image                     | 图像处理  | 1  |
| [Painter](/nodes/05/Painter.md)<br/><code>Painter</code>                                                           | image                     | 图像处理  | 5  |
| [预览图像](/nodes/05/PreviewImage.md) ★<br/><code>PreviewImage</code>                                                  | image                     | 输出落盘  | 1  |
| [保存动画（APNG）](/nodes/05/SaveAnimatedPNG.md)<br/><code>SaveAnimatedPNG</code>                                        | image                     | 输出落盘  | 4  |
| [保存动画（WEBP）](/nodes/05/SaveAnimatedWEBP.md)<br/><code>SaveAnimatedWEBP</code>                                      | image                     | 输出落盘  | 6  |
| [保存图像](/nodes/05/SaveImage.md) ★<br/><code>SaveImage</code>                                                        | image                     | 输出落盘  | 2  |
| [保存图像（高级）](/nodes/05/SaveImageAdvanced.md)<br/><code>SaveImageAdvanced</code>                                      | image                     | 输出落盘  | 3  |
| [保存图像数据集](/nodes/05/SaveImageDataSetToFolder.md)<br/><code>SaveImageDataSetToFolder</code>                         | image                     | 输出落盘  | 4  |
| [保存图像文本数据集](/nodes/05/SaveImageTextDataSetToFolder.md)<br/><code>SaveImageTextDataSetToFolder</code>               | image                     | 输出落盘  | 5  |
| [保存SVG](/nodes/05/SaveSVGNode.md)<br/><code>SaveSVGNode</code>                                                     | image                     | 输出落盘  | 2  |
| [网络摄像头捕获](/nodes/05/WebcamCapture.md)<br/><code>WebcamCapture</code>                                               | image                     | 图像处理  | 4  |
| [调整亮度](/nodes/05/AdjustBrightness.md)<br/><code>AdjustBrightness</code>                                            | image/adjustments         | 图像处理  | 2  |
| [调整对比度](/nodes/05/AdjustContrast.md)<br/><code>AdjustContrast</code>                                               | image/adjustments         | 图像处理  | 2  |
| [移除背景](/nodes/05/RemoveBackground.md)<br/><code>RemoveBackground</code>                                            | image/background removal  | 遮罩处理  | 2  |
| [批量图像](/nodes/05/BatchImagesNode.md)<br/><code>BatchImagesNode</code>                                              | image/batch               | 图像处理  | 1  |
| [组合图像批次](/nodes/05/ImageBatch.md) ★<br/><code>ImageBatch</code>                                                    | image/batch               | 图像处理  | 2  |
| [图像去重](/nodes/05/ImageDeduplication.md)<br/><code>ImageDeduplication</code>                                        | image/batch               | 图像处理  | 2  |
| [从批次获取图像](/nodes/05/ImageFromBatch.md) ★<br/><code>ImageFromBatch</code>                                           | image/batch               | 图像处理  | 3  |
| [图像表格](/nodes/05/ImageGrid.md)<br/><code>ImageGrid</code>                                                          | image/batch               | 图像处理  | 5  |
| [将图块列表合并为图像](/nodes/05/ImageMergeTileList.md)<br/><code>ImageMergeTileList</code>                                  | image/batch               | 图像处理  | 4  |
| [融合图像序列](/nodes/05/MergeImageLists.md)<br/><code>MergeImageLists</code>                                            | image/batch               | 图像处理  | 1  |
| [重设图像批次](/nodes/05/RebatchImages.md)<br/><code>RebatchImages</code>                                                | image/batch               | 图像处理  | 2  |
| [复制图像批次](/nodes/05/RepeatImageBatch.md) ★<br/><code>RepeatImageBatch</code>                                        | image/batch               | 图像处理  | 2  |
| [打乱图像数据集](/nodes/05/ShuffleDataset.md)<br/><code>ShuffleDataset</code>                                             | image/batch               | 图像处理  | 2  |
| [打乱图像文本数据集](/nodes/05/ShuffleImageTextDataset.md)<br/><code>ShuffleImageTextDataset</code>                         | image/batch               | 图像处理  | 3  |
| [将图像拆分为图块列表](/nodes/05/SplitImageToTileList.md)<br/><code>SplitImageToTileList</code>                              | image/batch               | 图像处理  | 4  |
| [转换图像色彩空间](/nodes/05/ImageColorSpace.md)<br/><code>ImageColorSpace</code>                                          | image/color               | 图像处理  | 3  |
| [反转图像](/nodes/05/ImageInvert.md) ★<br/><code>ImageInvert</code>                                                    | image/color               | 图像处理  | 1  |
| [图像RGB到YUV](/nodes/05/ImageRGBToYUV.md)<br/><code>ImageRGBToYUV</code>                                             | image/color               | 图像处理  | 1  |
| [SDR 转 HDR 图像](/nodes/05/ImageSDRToHDR.md)<br/><code>ImageSDRToHDR</code>                                          | image/color               | 图像处理  | 2  |
| [图像YUV到RGB](/nodes/05/ImageYUVToRGB.md)<br/><code>ImageYUVToRGB</code>                                             | image/color               | 图像处理  | 3  |
| [规格化图像](/nodes/05/NormalizeImages.md)<br/><code>NormalizeImages</code>                                             | image/color               | 图像处理  | 3  |
| [绘制边界框](/nodes/05/DrawBBoxes.md)<br/><code>DrawBBoxes</code>                                                       | image/detection           | 图像处理  | 2  |
| [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md)<br/><code>MediaPipeFaceLandmarker</code>                   | image/detection           | 包围盒   | 6  |
| [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md)<br/><code>MediaPipeFaceMask</code>                                | image/detection           | 遮罩处理  | 2  |
| [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md)<br/><code>MediaPipeFaceMeshVisualize</code>           | image/detection           | 图像处理  | 6  |
| [RT-DETR 检测](/nodes/05/RTDETR_detect.md)<br/><code>RTDETR_detect</code>                                            | image/detection           | 包围盒   | 5  |
| [SAM3 检测](/nodes/05/SAM3_Detect.md)<br/><code>SAM3_Detect</code>                                                   | image/detection           | 遮罩处理  | 9  |
| [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md)<br/><code>SAM3_TrackPreview</code>                                     | image/detection           | 输出落盘  | 4  |
| [SAM3 跟踪转 mask](/nodes/05/SAM3_TrackToMask.md)<br/><code>SAM3_TrackToMask</code>                                   | image/detection           | 遮罩处理  | 2  |
| [SAM3 视频跟踪](/nodes/05/SAM3_VideoTrack.md)<br/><code>SAM3_VideoTrack</code>                                         | image/detection           | 功能节点  | 7  |
| [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md)<br/><code>SAM3DBody_FaceExpression</code>             | image/detection           | 功能节点  | 9  |
| [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md)<br/><code>SAM3DBody_Loader</code>                                | image/detection           | 功能节点  | 1  |
| [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md)<br/><code>SAM3DBody_Predict</code>                              | image/detection           | 功能节点  | 7  |
| [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md)<br/><code>SAM3DBody_Render</code>                                      | image/detection           | 图像处理  | 6  |
| [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md)<br/><code>SAM3DBody_Smooth</code>                            | image/detection           | 功能节点  | 5  |
| [SDPoseDrawKeypoints](/nodes/05/SDPoseDrawKeypoints.md)<br/><code>SDPoseDrawKeypoints</code>                       | image/detection           | 图像处理  | 9  |
| [SDPoseFaceBBoxes](/nodes/05/SDPoseFaceBBoxes.md)<br/><code>SDPoseFaceBBoxes</code>                                | image/detection           | 包围盒   | 3  |
| [SDPoseKeypointExtractor](/nodes/05/SDPoseKeypointExtractor.md)<br/><code>SDPoseKeypointExtractor</code>           | image/detection           | 功能节点  | 5  |
| [Canny边缘检测](/nodes/05/Canny.md) ★<br/><code>Canny</code>                                                           | image/filters             | 图像处理  | 3  |
| [ColorTransfer](/nodes/05/ColorTransfer.md) ★<br/><code>ColorTransfer</code>                                       | image/filters             | 图像处理  | 5  |
| [图像添加噪声](/nodes/05/ImageAddNoise.md) ★<br/><code>ImageAddNoise</code>                                              | image/filters             | 图像处理  | 3  |
| [混合图像](/nodes/05/ImageBlend.md) ★<br/><code>ImageBlend</code>                                                      | image/filters             | 图像处理  | 4  |
| [模糊图像](/nodes/05/ImageBlur.md) ★<br/><code>ImageBlur</code>                                                        | image/filters             | 图像处理  | 3  |
| [量化图像](/nodes/05/ImageQuantize.md) ★<br/><code>ImageQuantize</code>                                                | image/filters             | 图像处理  | 3  |
| [锐化图像](/nodes/05/ImageSharpen.md) ★<br/><code>ImageSharpen</code>                                                  | image/filters             | 图像处理  | 4  |
| [图像形态学](/nodes/05/Morphology.md) ★<br/><code>Morphology</code>                                                     | image/filters             | 图像处理  | 3  |
| [将DA3几何体转换为网格](/nodes/05/DA3GeometryToMesh.md)<br/><code>DA3GeometryToMesh</code>                                  | image/geometry estimation | 3D 网格 | 7  |
| [运行 Depth Anything 3](/nodes/05/DA3Inference.md)<br/><code>DA3Inference</code>                                     | image/geometry estimation | 功能节点  | 5  |
| [渲染 Depth Anything 3](/nodes/05/DA3Render.md)<br/><code>DA3Render</code>                                           | image/geometry estimation | 图像处理  | 2  |
| [Marigold V2 后处理](/nodes/05/MarigoldV2PostProcess.md)<br/><code>MarigoldV2PostProcess</code>                       | image/geometry estimation | 图像处理  | 2  |
| [从 MoGe 几何数据获取视场](/nodes/05/MoGeGeometryToFOV.md)<br/><code>MoGeGeometryToFOV</code>                               | image/geometry estimation | 数值读取  | 3  |
| [MoGe 推理](/nodes/05/MoGeInference.md)<br/><code>MoGeInference</code>                                               | image/geometry estimation | 功能节点  | 8  |
| [MoGe 全景推理](/nodes/05/MoGePanoramaInference.md)<br/><code>MoGePanoramaInference</code>                             | image/geometry estimation | 功能节点  | 7  |
| [MoGe 点云映射到网格](/nodes/05/MoGePointMapToMesh.md)<br/><code>MoGePointMapToMesh</code>                                | image/geometry estimation | 3D 网格 | 5  |
| [MoGe 渲染](/nodes/05/MoGeRender.md)<br/><code>MoGeRender</code>                                                     | image/geometry estimation | 图像处理  | 2  |
| [后处理 SeedVR2 输出](/nodes/05/SeedVR2PostProcessing.md)<br/><code>SeedVR2PostProcessing</code>                        | image/post-processors     | 图像处理  | 3  |
| [预处理 SeedVR2 输入](/nodes/05/SeedVR2Preprocess.md)<br/><code>SeedVR2Preprocess</code>                                | image/pre-processors      | 图像处理  | 1  |
| [GLSL 着色器](/nodes/05/GLSLShader.md)<br/><code>GLSLShader</code>                                                    | image/shader              | 图像处理  | 7  |
| [裁剪图像（中心）](/nodes/05/CenterCropImages.md)<br/><code>CenterCropImages</code>                                        | image/transform           | 图像处理  | 3  |
| [CropByBBoxes](/nodes/05/CropByBBoxes.md)<br/><code>CropByBBoxes</code>                                            | image/transform           | 图像处理  | 6  |
| [裁剪图像](/nodes/05/ImageCrop.md) ★<br/><code>ImageCrop</code>                                                        | image/transform           | 图像处理  | 5  |
| [按遮罩裁剪图像](/nodes/05/ImageCropToMask.md) ★<br/><code>ImageCropToMask</code>                                         | image/transform           | 图像处理  | 7  |
| [图像裁剪](/nodes/05/ImageCropV2.md)<br/><code>ImageCropV2</code>                                                      | image/transform           | 图像处理  | 2  |
| [图像翻转](/nodes/05/ImageFlip.md) ★<br/><code>ImageFlip</code>                                                        | image/transform           | 图像处理  | 2  |
| [外补画板](/nodes/05/ImagePadForOutpaint.md) ★<br/><code>ImagePadForOutpaint</code>                                    | image/transform           | 图像处理  | 6  |
| [图像旋转](/nodes/05/ImageRotate.md) ★<br/><code>ImageRotate</code>                                                    | image/transform           | 图像处理  | 2  |
| [图像拼接](/nodes/05/ImageStitch.md) ★<br/><code>ImageStitch</code>                                                    | image/transform           | 图像处理  | 6  |
| [裁剪图像（随机）](/nodes/05/RandomCropImages.md)<br/><code>RandomCropImages</code>                                        | image/transform           | 图像处理  | 4  |
| [调整尺寸并填充图像](/nodes/05/ResizeAndPadImage.md)<br/><code>ResizeAndPadImage</code>                                     | image/transform           | 图像处理  | 5  |
| [调整图像/掩码大小](/nodes/05/ResizeImageMaskNode.md)<br/><code>ResizeImageMaskNode</code>                                 | image/transform           | 功能节点  | 3  |
| [缩放图像（长边）](/nodes/05/ResizeImagesByLongerEdge.md)<br/><code>ResizeImagesByLongerEdge</code>                        | image/transform           | 图像处理  | 2  |
| [Resize Images by Shorter Edge](/nodes/05/ResizeImagesByShorterEdge.md)<br/><code>ResizeImagesByShorterEdge</code> | image/transform           | 图像处理  | 2  |
| [缩放图像](/nodes/05/ImageScale.md) ★<br/><code>ImageScale</code>                                                      | image/upscaling           | 图像处理  | 5  |
| [缩放图像（比例）](/nodes/05/ImageScaleBy.md) ★<br/><code>ImageScaleBy</code>                                              | image/upscaling           | 图像处理  | 3  |
| [图像缩放到最大尺寸](/nodes/05/ImageScaleToMaxDimension.md)<br/><code>ImageScaleToMaxDimension</code>                       | image/upscaling           | 图像处理  | 3  |
| [缩放图像（像素）](/nodes/05/ImageScaleToTotalPixels.md) ★<br/><code>ImageScaleToTotalPixels</code>                        | image/upscaling           | 图像处理  | 4  |
| [使用模型放大图像](/nodes/05/ImageUpscaleWithModel.md) ★<br/><code>ImageUpscaleWithModel</code>                            | image/upscaling           | 图像处理  | 2  |

## 06 遮罩与合成

| 节点                                                                                                    | 分类                | 角色    | 参数 |
| ----------------------------------------------------------------------------------------------------- | ----------------- | ----- | -- |
| [合成图像（遮罩）](/nodes/06/ImageCompositeMasked.md) ★<br/><code>ImageCompositeMasked</code>                 | image/compositing | 图像处理  | 6  |
| [合并图像Alpha](/nodes/06/JoinImageWithAlpha.md)<br/><code>JoinImageWithAlpha</code>                      | image/compositing | 图像处理  | 2  |
| [Porter-Duff图像合成](/nodes/06/PorterDuffImageComposite.md)<br/><code>PorterDuffImageComposite</code>    | image/compositing | 图像处理  | 5  |
| [分离图像Alpha](/nodes/06/SplitImageWithAlpha.md)<br/><code>SplitImageWithAlpha</code>                    | image/compositing | 图像处理  | 1  |
| [批量mask](/nodes/06/BatchMasksNode.md)<br/><code>BatchMasksNode</code>                                 | image/mask        | 遮罩处理  | 1  |
| [裁剪遮罩](/nodes/06/CropMask.md) ★<br/><code>CropMask</code>                                             | image/mask        | 遮罩处理  | 5  |
| [羽化遮罩](/nodes/06/FeatherMask.md) ★<br/><code>FeatherMask</code>                                       | image/mask        | 遮罩处理  | 5  |
| [扩展遮罩](/nodes/06/GrowMask.md) ★<br/><code>GrowMask</code>                                             | image/mask        | 遮罩处理  | 3  |
| [图像颜色到遮罩](/nodes/06/ImageColorToMask.md) ★<br/><code>ImageColorToMask</code>                          | image/mask        | 遮罩处理  | 2  |
| [图像转换为遮罩](/nodes/06/ImageToMask.md) ★<br/><code>ImageToMask</code>                                    | image/mask        | 遮罩处理  | 2  |
| [反转遮罩](/nodes/06/InvertMask.md) ★<br/><code>InvertMask</code>                                         | image/mask        | 遮罩处理  | 1  |
| [合成遮罩](/nodes/06/MaskComposite.md) ★<br/><code>MaskComposite</code>                                   | image/mask        | 遮罩处理  | 5  |
| [预览遮罩](/nodes/06/MaskPreview.md) ★<br/><code>MaskPreview</code>                                       | image/mask        | 输出落盘  | 1  |
| [遮罩转换为图像](/nodes/06/MaskToImage.md) ★<br/><code>MaskToImage</code>                                    | image/mask        | 遮罩转图像 | 1  |
| [纯块遮罩](/nodes/06/SolidMask.md) ★<br/><code>SolidMask</code>                                           | image/mask        | 遮罩处理  | 3  |
| [遮罩阈值](/nodes/06/ThresholdMask.md) ★<br/><code>ThresholdMask</code>                                   | image/mask        | 遮罩处理  | 2  |
| [VOIDQuadmaskPreprocess](/nodes/06/VOIDQuadmaskPreprocess.md)<br/><code>VOIDQuadmaskPreprocess</code> | image/mask        | 遮罩处理  | 2  |

## 07 视频

| 节点                                                                                                             | 分类                  | 角色   | 参数 |
| -------------------------------------------------------------------------------------------------------------- | ------------------- | ---- | -- |
| [WanDancerPadKeyframes](/nodes/07/WanDancerPadKeyframes.md)<br/><code>WanDancerPadKeyframes</code>             | image/video         | 图像处理 | 4  |
| [WanDancerPadKeyframesList](/nodes/07/WanDancerPadKeyframesList.md)<br/><code>WanDancerPadKeyframesList</code> | image/video         | 图像处理 | 4  |
| [ConcatenateVideo](/nodes/07/ConcatenateVideo.md) ★<br/><code>ConcatenateVideo</code>                          | video               | 视频处理 | 3  |
| [创建视频](/nodes/07/CreateVideo.md) ★<br/><code>CreateVideo</code>                                                | video               | 视频处理 | 6  |
| [帧插值](/nodes/07/FrameInterpolate.md) ★<br/><code>FrameInterpolate</code>                                       | video               | 图像处理 | 3  |
| [获取视频元素](/nodes/07/GetVideoComponents.md) ★<br/><code>GetVideoComponents</code>                                | video               | 图像处理 | 1  |
| [加载视频](/nodes/07/LoadVideo.md) ★<br/><code>LoadVideo</code>                                                    | video               | 视频处理 | 1  |
| [加载视频（来自文件夹）](/nodes/07/LoadVideoDataSetFromFolder.md)<br/><code>LoadVideoDataSetFromFolder</code>             | video               | 视频处理 | 1  |
| [加载视频-文本（来自文件夹）](/nodes/07/LoadVideoTextDataSetFromFolder.md)<br/><code>LoadVideoTextDataSetFromFolder</code>  | video               | 视频处理 | 1  |
| [保存视频](/nodes/07/SaveVideo.md) ★<br/><code>SaveVideo</code>                                                    | video               | 输出落盘 | 4  |
| [保存WEBM](/nodes/07/SaveWEBM.md) ★<br/><code>SaveWEBM</code>                                                    | video               | 输出落盘 | 5  |
| \[视频切片]\(/nodes/07/Video Slice) ★<br/><code>Video Slice</code>                                                 | video               | 视频处理 | 4  |
| [裁剪视频](/nodes/07/VideoCrop.md)<br/><code>VideoCrop</code>                                                      | video               | 输出落盘 | 2  |
| [采样视频帧](/nodes/07/VideoFrameSample.md) ★<br/><code>VideoFrameSample</code>                                     | video               | 视频处理 | 4  |
| [修剪视频（高级）](/nodes/07/VideoTrim.md)<br/><code>VideoTrim</code>                                                  | video               | 输出落盘 | 3  |
| [打乱视频列表](/nodes/07/ShuffleVideoDataset.md)<br/><code>ShuffleVideoDataset</code>                                | video/batch         | 视频处理 | 2  |
| [打乱视频-文本对](/nodes/07/ShuffleVideoTextDataset.md)<br/><code>ShuffleVideoTextDataset</code>                      | video/batch         | 视频处理 | 3  |
| [LTXV预处理](/nodes/07/LTXVPreprocess.md)<br/><code>LTXVPreprocess</code>                                         | video/preprocessors | 图像处理 | 2  |
| [裁剪视频（时间随机）](/nodes/07/VideoRandomTemporalCrop.md)<br/><code>VideoRandomTemporalCrop</code>                    | video/transform     | 视频处理 | 3  |
| [裁剪视频（时间）](/nodes/07/VideoTemporalCrop.md)<br/><code>VideoTemporalCrop</code>                                  | video/transform     | 视频处理 | 3  |

## 08 音频

| 节点                                                                                 | 分类    | 角色   | 参数 |
| ---------------------------------------------------------------------------------- | ----- | ---- | -- |
| [音频调整音量](/nodes/08/AudioAdjustVolume.md) ★<br/><code>AudioAdjustVolume</code>      | audio | 音频处理 | 2  |
| [音频拼接](/nodes/08/AudioConcat.md) ★<br/><code>AudioConcat</code>                    | audio | 音频处理 | 3  |
| [音频均衡器（三段）](/nodes/08/AudioEqualizer3Band.md)<br/><code>AudioEqualizer3Band</code> | audio | 音频处理 | 8  |
| [音频合并](/nodes/08/AudioMerge.md) ★<br/><code>AudioMerge</code>                      | audio | 音频处理 | 3  |
| [空音频](/nodes/08/EmptyAudio.md) ★<br/><code>EmptyAudio</code>                       | audio | 音频处理 | 3  |
| [音频通道合并](/nodes/08/JoinAudioChannels.md) ★<br/><code>JoinAudioChannels</code>      | audio | 音频处理 | 2  |
| [加载音频](/nodes/08/LoadAudio.md) ★<br/><code>LoadAudio</code>                        | audio | 音频处理 | 1  |
| [预览音频](/nodes/08/PreviewAudio.md) ★<br/><code>PreviewAudio</code>                  | audio | 输出落盘 | 1  |
| [录制音频](/nodes/08/RecordAudio.md)<br/><code>RecordAudio</code>                      | audio | 音频处理 | 1  |
| [保存音频](/nodes/08/SaveAudio.md) ★<br/><code>SaveAudio</code>                        | audio | 输出落盘 | 2  |
| [保存音频（高级）](/nodes/08/SaveAudioAdvanced.md)<br/><code>SaveAudioAdvanced</code>      | audio | 输出落盘 | 3  |
| [保存音频 (MP3)](/nodes/08/SaveAudioMP3.md)<br/><code>SaveAudioMP3</code>              | audio | 输出落盘 | 3  |
| [保存音频 (Opus)](/nodes/08/SaveAudioOpus.md)<br/><code>SaveAudioOpus</code>           | audio | 输出落盘 | 3  |
| [分离音频通道](/nodes/08/SplitAudioChannels.md) ★<br/><code>SplitAudioChannels</code>    | audio | 音频处理 | 1  |
| [修剪音频时长](/nodes/08/TrimAudioDuration.md)<br/><code>TrimAudioDuration</code>        | audio | 音频处理 | 3  |

## 09 文本

| 节点                                                                                                    | 分类   | 角色   | 参数 |
| ----------------------------------------------------------------------------------------------------- | ---- | ---- | -- |
| [文本前添加](/nodes/09/AddTextPrefix.md)<br/><code>AddTextPrefix</code>                                    | text | 文本工具 | 2  |
| [文本后添加](/nodes/09/AddTextSuffix.md)<br/><code>AddTextSuffix</code>                                    | text | 文本工具 | 2  |
| [构建 JSON 提示（Ideogram）](/nodes/09/BuildJsonPromptIdeogram.md)<br/><code>BuildJsonPromptIdeogram</code> | text | 功能节点 | 8  |
| [大小写转换器](/nodes/09/CaseConverter.md)<br/><code>CaseConverter</code>                                   | text | 文本工具 | 2  |
| [数组转字符串](/nodes/09/ConvertArrayToString.md)<br/><code>ConvertArrayToString</code>                     | text | 文本工具 | 2  |
| [字典转字符串](/nodes/09/ConvertDictionaryToString.md)<br/><code>ConvertDictionaryToString</code>           | text | 文本工具 | 2  |
| [从JSON提取字符串](/nodes/09/JsonExtractString.md)<br/><code>JsonExtractString</code>                       | text | 文本工具 | 2  |
| [融合文本序列](/nodes/09/MergeTextLists.md)<br/><code>MergeTextLists</code>                                 | text | 文本工具 | 1  |
| [正则表达式提取](/nodes/09/RegexExtract.md)<br/><code>RegexExtract</code>                                    | text | 文本工具 | 7  |
| [正则表达式匹配](/nodes/09/RegexMatch.md)<br/><code>RegexMatch</code>                                        | text | 逻辑   | 5  |
| [正则表达式替换](/nodes/09/RegexReplace.md)<br/><code>RegexReplace</code>                                    | text | 文本工具 | 7  |
| [替换文本](/nodes/09/ReplaceText.md)<br/><code>ReplaceText</code>                                         | text | 文本工具 | 3  |
| [保存文本](/nodes/09/SaveText.md) ★<br/><code>SaveText</code>                                             | text | 输出落盘 | 3  |
| [比较](/nodes/09/StringCompare.md)<br/><code>StringCompare</code>                                       | text | 逻辑   | 4  |
| [连接](/nodes/09/StringConcatenate.md)<br/><code>StringConcatenate</code>                               | text | 文本工具 | 3  |
| [包含](/nodes/09/StringContains.md)<br/><code>StringContains</code>                                     | text | 逻辑   | 3  |
| [格式化文本](/nodes/09/StringFormat.md)<br/><code>StringFormat</code>                                      | text | 文本工具 | 2  |
| [长度](/nodes/09/StringLength.md)<br/><code>StringLength</code>                                         | text | 数值读取 | 1  |
| [替换](/nodes/09/StringReplace.md)<br/><code>StringReplace</code>                                       | text | 文本工具 | 3  |
| [子字符串](/nodes/09/StringSubstring.md)<br/><code>StringSubstring</code>                                 | text | 文本工具 | 3  |
| [修剪](/nodes/09/StringTrim.md)<br/><code>StringTrim</code>                                             | text | 文本工具 | 2  |
| [清理空字符](/nodes/09/StripWhitespace.md)<br/><code>StripWhitespace</code>                                | text | 文本工具 | 1  |
| [TextGenerate](/nodes/09/TextGenerate.md)<br/><code>TextGenerate</code>                               | text | 文本工具 | 11 |
| [TextGenerateLTX2Prompt](/nodes/09/TextGenerateLTX2Prompt.md)<br/><code>TextGenerateLTX2Prompt</code> | text | 文本工具 | 11 |
| [绘制文字覆盖](/nodes/09/TextOverlay.md)<br/><code>TextOverlay</code>                                       | text | 图像处理 | 7  |
| [文本半角](/nodes/09/TextToLowercase.md)<br/><code>TextToLowercase</code>                                 | text | 文本工具 | 1  |
| [文本全角](/nodes/09/TextToUppercase.md)<br/><code>TextToUppercase</code>                                 | text | 文本工具 | 1  |
| [截断文本](/nodes/09/TruncateText.md)<br/><code>TruncateText</code>                                       | text | 文本工具 | 2  |

## 10 工具与流程控制

| 节点                                                                                         | 分类                  | 角色   | 参数 |
| ------------------------------------------------------------------------------------------ | ------------------- | ---- | -- |
| [LoopIteration](/nodes/10/LoopIteration.md)<br/><code>LoopIteration</code>                 | sd                  | 数值读取 | 6  |
| [LoopProgress](/nodes/10/LoopProgress.md)<br/><code>LoopProgress</code>                    | sd                  | 输出落盘 | 3  |
| [LoopResult](/nodes/10/LoopResult.md)<br/><code>LoopResult</code>                          | sd                  | 输出落盘 | 1  |
| [颜色转RGB整数](/nodes/10/ColorToRGBInt.md)<br/><code>ColorToRGBInt</code>                      | utilities           | 数值读取 | 1  |
| [数学表达式](/nodes/10/ComfyMathExpression.md)<br/><code>ComfyMathExpression</code>             | utilities           | 数值读取 | 2  |
| [数字转换](/nodes/10/ComfyNumberConvert.md)<br/><code>ComfyNumberConvert</code>                | utilities           | 数值读取 | 1  |
| [创建边界框](/nodes/10/CreateBoundingBoxes.md)<br/><code>CreateBoundingBoxes</code>             | utilities           | 输出落盘 | 6  |
| [创建列表](/nodes/10/CreateList.md)<br/><code>CreateList</code>                                | utilities           | 功能节点 | 1  |
| [曲线编辑器](/nodes/10/CurveEditor.md)<br/><code>CurveEditor</code>                             | utilities           | 功能节点 | 2  |
| [自定义组合](/nodes/10/CustomCombo.md)<br/><code>CustomCombo</code>                             | utilities           | 文本工具 | 1  |
| [GetItemFromList](/nodes/10/GetItemFromList.md)<br/><code>GetItemFromList</code>           | utilities           | 功能节点 | 2  |
| [图像直方图](/nodes/10/ImageHistogram.md)<br/><code>ImageHistogram</code>                       | utilities           | 功能节点 | 1  |
| [预览任意](/nodes/10/PreviewAny.md)<br/><code>PreviewAny</code>                                | utilities           | 输出落盘 | 1  |
| [分辨率选择器](/nodes/10/ResolutionSelector.md)<br/><code>ResolutionSelector</code>              | utilities           | 数值读取 | 4  |
| [种子](/nodes/10/SeedNode.md)<br/><code>SeedNode</code>                                      | utilities           | 数值读取 | 1  |
| [与](/nodes/10/ComfyAndNode.md)<br/><code>ComfyAndNode</code>                               | utilities/logic     | 逻辑   | 1  |
| [非](/nodes/10/ComfyNotNode.md)<br/><code>ComfyNotNode</code>                               | utilities/logic     | 逻辑   | 1  |
| [或](/nodes/10/ComfyOrNode.md)<br/><code>ComfyOrNode</code>                                 | utilities/logic     | 逻辑   | 1  |
| [切换](/nodes/10/ComfySwitchNode.md)<br/><code>ComfySwitchNode</code>                        | utilities/logic     | 功能节点 | 3  |
| [EndLoop](/nodes/10/EndLoop.md)<br/><code>EndLoop</code>                                   | utilities/looping   | 功能节点 | 4  |
| [StartLoop](/nodes/10/StartLoop.md)<br/><code>StartLoop</code>                             | utilities/looping   | 数值读取 | 4  |
| [布尔值](/nodes/10/PrimitiveBoolean.md)<br/><code>PrimitiveBoolean</code>                     | utilities/primitive | 逻辑   | 1  |
| [边界框](/nodes/10/PrimitiveBoundingBox.md)<br/><code>PrimitiveBoundingBox</code>             | utilities/primitive | 包围盒  | 4  |
| [浮点数](/nodes/10/PrimitiveFloat.md)<br/><code>PrimitiveFloat</code>                         | utilities/primitive | 数值读取 | 1  |
| [整数](/nodes/10/PrimitiveInt.md)<br/><code>PrimitiveInt</code>                              | utilities/primitive | 数值读取 | 1  |
| [字符串](/nodes/10/PrimitiveString.md)<br/><code>PrimitiveString</code>                       | utilities/primitive | 文本工具 | 1  |
| [字符串（多行）](/nodes/10/PrimitiveStringMultiline.md)<br/><code>PrimitiveStringMultiline</code> | utilities/primitive | 文本工具 | 1  |

## 11 3D 与网格

| 节点                                                                                     | 分类           | 角色    | 参数 |
| -------------------------------------------------------------------------------------- | ------------ | ----- | -- |
| [创建 3D 动画文件](/nodes/11/BuildPoseFile.md)<br/><code>BuildPoseFile</code>                | 3d           | 功能节点  | 6  |
| [Compose Camera Angle Prompt](/nodes/11/CameraAngle.md)<br/><code>CameraAngle</code>   | 3d           | 文本工具  | 5  |
| [创建相机信息](/nodes/11/CreateCameraInfo.md)<br/><code>CreateCameraInfo</code>              | 3d           | 功能节点  | 9  |
| [获取 3D 组件](/nodes/11/Get3DComponents.md)<br/><code>Get3DComponents</code>              | 3d           | 3D 网格 | 1  |
| [加载3D](/nodes/11/Load3D.md) ★<br/><code>Load3D</code>                                  | 3d           | 图像处理  | 4  |
| [加载3D（高级）](/nodes/11/Load3DAdvanced.md)<br/><code>Load3DAdvanced</code>                | 3d           | 数值读取  | 4  |
| [创建 3D 文件（来自网格）](/nodes/11/MeshToFile3D.md)<br/><code>MeshToFile3D</code>              | 3d           | 功能节点  | 1  |
| [预览3D](/nodes/11/Preview3D.md) ★<br/><code>Preview3D</code>                            | 3d           | 输出落盘  | 3  |
| [3D 预览（高级）](/nodes/11/Preview3DAdvanced.md)<br/><code>Preview3DAdvanced</code>         | 3d           | 输出落盘  | 6  |
| [预览 Splat](/nodes/11/PreviewGaussianSplat.md)<br/><code>PreviewGaussianSplat</code>    | 3d           | 输出落盘  | 6  |
| [预览点云](/nodes/11/PreviewPointCloud.md)<br/><code>PreviewPointCloud</code>              | 3d           | 输出落盘  | 6  |
| [保存 3D（高级）](/nodes/11/Save3DAdvanced.md)<br/><code>Save3DAdvanced</code>               | 3d           | 输出落盘  | 7  |
| [保存 Splat](/nodes/11/SaveGaussianSplat.md) ★<br/><code>SaveGaussianSplat</code>        | 3d           | 输出落盘  | 7  |
| [保存GLB](/nodes/11/SaveGLB.md) ★<br/><code>SaveGLB</code>                               | 3d           | 输出落盘  | 2  |
| [保存点云](/nodes/11/SavePointCloud.md)<br/><code>SavePointCloud</code>                    | 3d           | 输出落盘  | 7  |
| [体素到网格](/nodes/11/VoxelToMesh.md)<br/><code>VoxelToMesh</code>                         | 3d           | 3D 网格 | 3  |
| [体素到网格（基础）](/nodes/11/VoxelToMeshBasic.md)<br/><code>VoxelToMeshBasic</code>           | 3d           | 3D 网格 | 2  |
| [网格简化](/nodes/11/DecimateMesh.md)<br/><code>DecimateMesh</code>                        | 3d/mesh      | 3D 网格 | 3  |
| [填充孔洞](/nodes/11/FillHoles.md)<br/><code>FillHoles</code>                              | 3d/mesh      | 3D 网格 | 5  |
| [获取网格信息](/nodes/11/GetMeshInfo.md)<br/><code>GetMeshInfo</code>                        | 3d/mesh      | 3D 网格 | 1  |
| [合并网格](/nodes/11/MergeMeshes.md)<br/><code>MergeMeshes</code>                          | 3d/mesh      | 3D 网格 | 1  |
| [平滑网格法线](/nodes/11/MeshSmoothNormals.md)<br/><code>MeshSmoothNormals</code>            | 3d/mesh      | 3D 网格 | 2  |
| [为网格着色](/nodes/11/PaintMesh.md)<br/><code>PaintMesh</code>                             | 3d/mesh      | 3D 网格 | 2  |
| [重新网格化网格（窄带 DC）](/nodes/11/RemeshMesh.md)<br/><code>RemeshMesh</code>                  | 3d/mesh      | 3D 网格 | 9  |
| [渲染网格](/nodes/11/RenderMesh.md)<br/><code>RenderMesh</code>                            | 3d/mesh      | 图像处理  | 7  |
| [旋转网格](/nodes/11/RotateMesh.md)<br/><code>RotateMesh</code>                            | 3d/mesh      | 3D 网格 | 2  |
| [焊接顶点](/nodes/11/WeldVertices.md)<br/><code>WeldVertices</code>                        | 3d/mesh      | 3D 网格 | 3  |
| [获取 Splat](/nodes/11/File3DToSplat.md)<br/><code>File3DToSplat</code>                  | 3d/splat     | 高斯泼溅  | 1  |
| [获取 Splat 数量](/nodes/11/GetSplatCount.md)<br/><code>GetSplatCount</code>               | 3d/splat     | 高斯泼溅  | 1  |
| [合并 Splats](/nodes/11/MergeSplat.md)<br/><code>MergeSplat</code>                       | 3d/splat     | 高斯泼溅  | 1  |
| [渲染 Splat](/nodes/11/RenderSplat.md)<br/><code>RenderSplat</code>                      | 3d/splat     | 图像处理  | 12 |
| [创建 3D 文件（由 Splat）](/nodes/11/SplatToFile3D.md)<br/><code>SplatToFile3D</code>         | 3d/splat     | 功能节点  | 2  |
| [从 Splat 提取网格](/nodes/11/SplatToMesh.md)<br/><code>SplatToMesh</code>                  | 3d/splat     | 3D 网格 | 8  |
| [变换 Splat](/nodes/11/TransformSplat.md)<br/><code>TransformSplat</code>                | 3d/splat     | 高斯泼溅  | 10 |
| [将纹理应用到网格](/nodes/11/ApplyTextureToMesh.md)<br/><code>ApplyTextureToMesh</code>        | 3d/texturing | 3D 网格 | 6  |
| [烘焙环境光遮蔽](/nodes/11/BakeAmbientOcclusion.md)<br/><code>BakeAmbientOcclusion</code>     | 3d/texturing | 图像处理  | 7  |
| [从网格烘焙法线贴图](/nodes/11/BakeNormalMapFromMesh.md)<br/><code>BakeNormalMapFromMesh</code> | 3d/texturing | 图像处理  | 5  |
| [从体素烘焙纹理](/nodes/11/BakeTextureFromVoxel.md)<br/><code>BakeTextureFromVoxel</code>     | 3d/texturing | 图像处理  | 4  |
| [网格纹理转图像](/nodes/11/MeshTextureToImage.md)<br/><code>MeshTextureToImage</code>         | 3d/texturing | 图像处理  | 1  |
| [渲染 UV 图集](/nodes/11/RenderUVAtlas.md)<br/><code>RenderUVAtlas</code>                  | 3d/texturing | 图像处理  | 2  |
| [展开网格 UV](/nodes/11/UnwrapMesh.md)<br/><code>UnwrapMesh</code>                         | 3d/texturing | 3D 网格 | 5  |

## 12 高级与实验

| 节点                                                                                                                                             | 分类                                 | 角色      | 参数 |
| ---------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------- | ------- | -- |
| [Wan块置换](/nodes/12/wanBlockSwap.md)<br/><code>wanBlockSwap</code>                                                                              |                                    | 模型补丁    | 1  |
| [EasyCache](/nodes/12/EasyCache.md)<br/><code>EasyCache</code>                                                                                 | advanced/debug                     | 模型补丁    | 5  |
| [惰性缓存](/nodes/12/LazyCache.md)<br/><code>LazyCache</code>                                                                                      | advanced/debug                     | 模型补丁    | 5  |
| [模型计算Dtype](/nodes/12/ModelComputeDtype.md)<br/><code>ModelComputeDtype</code>                                                                 | advanced/debug                     | 模型补丁    | 2  |
| [CFG归一化](/nodes/12/CFGNorm.md)<br/><code>CFGNorm</code>                                                                                        | advanced/guidance                  | 模型补丁    | 3  |
| [CFGZeroStar](/nodes/12/CFGZeroStar.md)<br/><code>CFGZeroStar</code>                                                                           | advanced/guidance                  | 模型补丁    | 1  |
| [LTXV 模态引导（音视频耦合）](/nodes/12/LTXVModalityGuidance.md)<br/><code>LTXVModalityGuidance</code>                                                    | advanced/guidance                  | 模型补丁    | 4  |
| [LTXV 时空引导（STG）](/nodes/12/LTXVSpatioTemporalGuidance.md)<br/><code>LTXVSpatioTemporalGuidance</code>                                          | advanced/guidance                  | 模型补丁    | 5  |
| [归一化注意力引导](/nodes/12/NAGuidance.md)<br/><code>NAGuidance</code>                                                                                | advanced/guidance                  | 模型补丁    | 4  |
| [跳过层引导（DiT）](/nodes/12/SkipLayerGuidanceDiT.md)<br/><code>SkipLayerGuidanceDiT</code>                                                          | advanced/guidance                  | 模型补丁    | 7  |
| [跳过层引导（DiT简化）](/nodes/12/SkipLayerGuidanceDiTSimple.md)<br/><code>SkipLayerGuidanceDiTSimple</code>                                            | advanced/guidance                  | 模型补丁    | 5  |
| [跳过层引导（SD3）](/nodes/12/SkipLayerGuidanceSD3.md)<br/><code>SkipLayerGuidanceSD3</code>                                                          | advanced/guidance                  | 模型补丁    | 5  |
| [切向阻尼CFG](/nodes/12/TCFG.md)<br/><code>TCFG</code>                                                                                             | advanced/guidance                  | 模型补丁    | 1  |
| [条件间隔范围](/nodes/12/ConditioningTimestepsRange.md)<br/><code>ConditioningTimestepsRange</code>                                                  | advanced/hooks                     | 功能节点    | 2  |
| [设置CLIP约束](/nodes/12/SetClipHooks.md)<br/><code>SetClipHooks</code>                                                                            | advanced/hooks/clip                | CLIP 处理 | 4  |
| [组合钩子（2 路）](/nodes/12/CombineHooks2.md)<br/><code>CombineHooks2</code>                                                                         | advanced/hooks/combine             | 钩子      | 2  |
| [组合钩子（4 路）](/nodes/12/CombineHooks4.md)<br/><code>CombineHooks4</code>                                                                         | advanced/hooks/combine             | 钩子      | 4  |
| [组合钩子（8 路）](/nodes/12/CombineHooks8.md)<br/><code>CombineHooks8</code>                                                                         | advanced/hooks/combine             | 钩子      | 8  |
| [条件对合并](/nodes/12/PairConditioningCombine.md)<br/><code>PairConditioningCombine</code>                                                         | advanced/hooks/cond pair           | 条件修饰    | 4  |
| [双路条件默认合并](/nodes/12/PairConditioningSetDefaultCombine.md)<br/><code>PairConditioningSetDefaultCombine</code>                                  | advanced/hooks/cond pair           | 条件修饰    | 5  |
| [条件对设置属性](/nodes/12/PairConditioningSetProperties.md)<br/><code>PairConditioningSetProperties</code>                                           | advanced/hooks/cond pair           | 条件修饰    | 7  |
| [条件对设置属性合并](/nodes/12/PairConditioningSetPropertiesAndCombine.md)<br/><code>PairConditioningSetPropertiesAndCombine</code>                     | advanced/hooks/cond pair           | 条件修饰    | 9  |
| [条件默认合并](/nodes/12/ConditioningSetDefaultCombine.md)<br/><code>ConditioningSetDefaultCombine</code>                                            | advanced/hooks/cond single         | 条件修饰    | 3  |
| [条件设置属性](/nodes/12/ConditioningSetProperties.md)<br/><code>ConditioningSetProperties</code>                                                    | advanced/hooks/cond single         | 条件修饰    | 6  |
| [条件设置属性合并](/nodes/12/ConditioningSetPropertiesAndCombine.md)<br/><code>ConditioningSetPropertiesAndCombine</code>                              | advanced/hooks/cond single         | 条件修饰    | 7  |
| [创建约束LoRA](/nodes/12/CreateHookLora.md)<br/><code>CreateHookLora</code>                                                                        | advanced/hooks/create              | 钩子      | 4  |
| [创建约束LoRA（仅模型）](/nodes/12/CreateHookLoraModelOnly.md)<br/><code>CreateHookLoraModelOnly</code>                                                 | advanced/hooks/create              | 钩子      | 3  |
| [创建约束模型为LoRA](/nodes/12/CreateHookModelAsLora.md)<br/><code>CreateHookModelAsLora</code>                                                       | advanced/hooks/create              | 钩子      | 4  |
| [创建约束模型为LoRA（仅模型）](/nodes/12/CreateHookModelAsLoraModelOnly.md)<br/><code>CreateHookModelAsLoraModelOnly</code>                                | advanced/hooks/create              | 钩子      | 3  |
| [创建约束关键帧](/nodes/12/CreateHookKeyframe.md)<br/><code>CreateHookKeyframe</code>                                                                 | advanced/hooks/scheduling          | 钩子关键帧   | 3  |
| [从浮点数创建约束关键帧](/nodes/12/CreateHookKeyframesFromFloats.md)<br/><code>CreateHookKeyframesFromFloats</code>                                       | advanced/hooks/scheduling          | 钩子关键帧   | 5  |
| [创建约束关键帧插值](/nodes/12/CreateHookKeyframesInterpolated.md)<br/><code>CreateHookKeyframesInterpolated</code>                                     | advanced/hooks/scheduling          | 钩子关键帧   | 8  |
| [设置约束关键帧](/nodes/12/SetHookKeyframes.md)<br/><code>SetHookKeyframes</code>                                                                     | advanced/hooks/scheduling          | 钩子      | 2  |
| [多GPU CFG 拆分](/nodes/12/MultiGPU_WorkUnits.md)<br/><code>MultiGPU_WorkUnits</code>                                                             | advanced/multigpu                  | 模型补丁    | 2  |
| [选择 CLIP 设备](/nodes/12/SelectCLIPDevice.md)<br/><code>SelectCLIPDevice</code>                                                                  | advanced/multigpu                  | CLIP 处理 | 2  |
| [选择模型设备](/nodes/12/SelectModelDevice.md)<br/><code>SelectModelDevice</code>                                                                    | advanced/multigpu                  | 模型补丁    | 2  |
| [选择VAE设备](/nodes/12/SelectVAEDevice.md)<br/><code>SelectVAEDevice</code>                                                                       | advanced/multigpu                  | VAE 加载  | 2  |
| [差异扩散DifferentialDiffusion](/nodes/12/DifferentialDiffusion.md) ★<br/><code>DifferentialDiffusion</code>                                       | experimental                       | 模型补丁    | 2  |
| [Flux KV 缓存](/nodes/12/FluxKVCache.md)<br/><code>FluxKVCache</code>                                                                            | experimental                       | 模型补丁    | 1  |
| [FreSca](/nodes/12/FreSca.md)<br/><code>FreSca</code>                                                                                          | experimental                       | 模型补丁    | 4  |
| [混合Latent](/nodes/12/LatentBlend.md)<br/><code>LatentBlend</code>                                                                              | experimental                       | 潜空间处理   | 3  |
| [保存LoRA](/nodes/12/LoraSave.md) ★<br/><code>LoraSave</code>                                                                                    | experimental                       | 输出落盘    | 6  |
| [真寻太可爱了，她应该有个更好的引导功能！！(。・ω・。)](/nodes/12/Mahiro.md)<br/><code>Mahiro</code>                                                                    | experimental                       | 模型补丁    | 1  |
| [Perp-Neg（已弃用，使用PerpNegGuider）](/nodes/12/PerpNeg.md)<br/><code>PerpNeg</code>                                                                 | experimental                       | 模型补丁    | 3  |
| [PerpNeg引导器](/nodes/12/PerpNegGuider.md)<br/><code>PerpNegGuider</code>                                                                        | experimental                       | 引导器     | 6  |
| [EuleCFG++采样器](/nodes/12/SamplerEulerCFGpp.md)<br/><code>SamplerEulerCFGpp</code>                                                              | experimental                       | 采样器对象   | 1  |
| [SAG自注意力引导](/nodes/12/SelfAttentionGuidance.md) ★<br/><code>SelfAttentionGuidance</code>                                                       | experimental                       | 模型补丁    | 3  |
| [Torch编译模型](/nodes/12/TorchCompileModel.md) ★<br/><code>TorchCompileModel</code>                                                               | experimental                       | 模型补丁    | 2  |
| [CLIP注意力相乘](/nodes/12/CLIPAttentionMultiply.md)<br/><code>CLIPAttentionMultiply</code>                                                         | experimental/attention_experiments | CLIP 处理 | 5  |
| [UNet交叉注意力乘数](/nodes/12/UNetCrossAttentionMultiply.md)<br/><code>UNetCrossAttentionMultiply</code>                                             | experimental/attention_experiments | 模型补丁    | 5  |
| [UNet自注意力乘数](/nodes/12/UNetSelfAttentionMultiply.md)<br/><code>UNetSelfAttentionMultiply</code>                                                | experimental/attention_experiments | 模型补丁    | 5  |
| [UNet时间注意力乘数](/nodes/12/UNetTemporalAttentionMultiply.md)<br/><code>UNetTemporalAttentionMultiply</code>                                       | experimental/attention_experiments | 模型补丁    | 5  |
| [Stable Cascade_超分辨率ControlNet](/nodes/12/StableCascade_SuperResolutionControlnet.md)<br/><code>StableCascade_SuperResolutionControlnet</code> | experimental/stable cascade        | 图像编码    | 2  |

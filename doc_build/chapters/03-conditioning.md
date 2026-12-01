> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 03 条件编码

提示词、参考图、遮罩区域、时间区间，最终都会变成同一件事：CONDITIONING。编码节点负责「把输入翻译成条件」，修饰节点负责「在条件上叠加约束」。理解这一章，就能解释为什么同样的提示词换个编码器效果完全不同。

## 关联工作流

### ControlNet 结构控制

![ControlNet 结构控制](/svg/wf-controlnet.svg)

<p class="figcap">参考图先过预处理器（Canny / Depth / OpenPose）得到控制图，再由 ControlNetApplyAdvanced 把控制信号压进正负条件。强度 0.6-0.9、结束百分比 0.6-0.8 是通用起手值。</p>

## 本章节点分布

| 分类                                             | 中文名                              | 节点数 |
| ---------------------------------------------- | -------------------------------- | --- |
| `model/conditioning`                           | 条件编码                             | 16  |
| `model/conditioning/ltxv`                      | 条件编码 · LTXV                      | 12  |
| `model/conditioning/transform`                 | 条件编码 · 条件变换                      | 11  |
| `model/conditioning/flux`                      | 条件编码 · Flux                      | 6   |
| `model/conditioning/trellis`                   | 条件编码 · TRELLIS                   | 6   |
| `model/conditioning/wan/move`                  | 条件编码 · Wan · Move                | 6   |
| `model/conditioning/controlnet`                | 条件编码 · ControlNet                | 5   |
| `model/conditioning/hunyuan video`             | 条件编码 · 混元视频                      | 5   |
| `model/conditioning/qwen image`                | 条件编码 · Qwen-Image                | 4   |
| `model/conditioning/minimax`                   | 条件编码 · MiniMax                   | 3   |
| `model/conditioning/stable diffusion`          | 条件编码 · Stable Diffusion          | 3   |
| `model/conditioning/wan`                       | 条件编码 · Wan                       | 3   |
| `model/conditioning/wan/animate`               | 条件编码 · Wan · Animate             | 3   |
| `model/conditioning/yue2`                      | 条件编码 · YuE2                      | 3   |
| `model/conditioning/ace`                       | 条件编码 · ACE-Step                  | 2   |
| `model/conditioning/cosmos`                    | 条件编码 · Cosmos                    | 2   |
| `model/conditioning/hidream`                   | 条件编码 · HiDream                   | 2   |
| `model/conditioning/hunyuan 3d`                | 条件编码 · 混元 3D                     | 2   |
| `model/conditioning/kandinsky`                 | 条件编码 · Kandinsky                 | 2   |
| `model/conditioning/stable zero123`            | 条件编码 · Stable Zero123            | 2   |
| `model/conditioning/triposplat`                | 条件编码 · TripoSplat                | 2   |
| `model/conditioning/wan/camera`                | 条件编码 · Wan · Camera              | 2   |
| `model/conditioning/wan/dancer`                | 条件编码 · Wan · Dancer              | 2   |
| `model/conditioning/wan/fun control`           | 条件编码 · Wan · Fun Control         | 2   |
| `model/conditioning/wan/scail`                 | 条件编码 · Wan · SCAIL               | 2   |
| `model/conditioning/wan/sound`                 | 条件编码 · Wan · Sound               | 2   |
| `model/conditioning/autoregressive`            | 条件编码 · 自回归视频                     | 1   |
| `model/conditioning/bernini`                   | 条件编码 · Bernini                   | 1   |
| `model/conditioning/boogu`                     | 条件编码 · Boogu                     | 1   |
| `model/conditioning/gligen`                    | 条件编码 · GLIGEN                    | 1   |
| `model/conditioning/hunyuan image`             | 条件编码 · 混元图像                      | 1   |
| `model/conditioning/instructpix2pix`           | 条件编码 · InstructPix2Pix           | 1   |
| `model/conditioning/joyimage`                  | 条件编码 · JoyImage                  | 1   |
| `model/conditioning/lotus`                     | 条件编码 · Lotus                     | 1   |
| `model/conditioning/lumina`                    | 条件编码 · Lumina                    | 1   |
| `model/conditioning/mage`                      | 条件编码 · Mage                      | 1   |
| `model/conditioning/ming image`                | 条件编码 · Ming                      | 1   |
| `model/conditioning/minimax music`             | 条件编码 · MiniMax 音乐                | 1   |
| `model/conditioning/moss_image`                | 条件编码 · MOSS                      | 1   |
| `model/conditioning/photomaker`                | 条件编码 · PhotoMaker                | 1   |
| `model/conditioning/pixart`                    | 条件编码 · PixArt                    | 1   |
| `model/conditioning/stable audio`              | 条件编码 · Stable Audio              | 1   |
| `model/conditioning/stable cascade`            | 条件编码 · Stable Cascade            | 1   |
| `model/conditioning/stable diffusion upscaler` | 条件编码 · Stable Diffusion Upscaler | 1   |
| `model/conditioning/stable video`              | 条件编码 · Stable Video Diffusion    | 1   |
| `model/conditioning/stable video 3d`           | 条件编码 · SV3D                      | 1   |
| `model/conditioning/void`                      | 条件编码 · VOID                      | 1   |
| `model/conditioning/wan/fun inpaint`           | 条件编码 · Wan · Fun Inpaint         | 1   |
| `model/conditioning/wan/humo`                  | 条件编码 · Wan · Humo                | 1   |
| `model/conditioning/wan/infinite talk`         | 条件编码 · Wan · Infinite Talk       | 1   |
| `model/conditioning/wan/phantom subject`       | 条件编码 · Wan · Phantom Subject     | 1   |
| `model/conditioning/wan/vace`                  | 条件编码 · Wan · Vace                | 1   |
| `model/conditioning/z-image`                   | 条件编码 · Z-Image                   | 1   |

## 节点清单

### 条件编码

<span class="catpath">`model/conditioning` · 16 个</span>

| 节点                                                                                                      | 角色      | 参数 | 输出                                   |
| ------------------------------------------------------------------------------------------------------- | ------- | -- | ------------------------------------ |
| [音频编码器编码](/nodes/03/AudioEncoderEncode.md)<br/><code>AudioEncoderEncode</code>                          | 功能节点    | 2  | AUDIO_ENCODER_OUTPUT                 |
| [ClipSetLastLayer](/nodes/03/CLIPSetLastLayer.md) ★<br/><code>CLIPSetLastLayer</code>                   | CLIP 处理 | 2  | CLIP                                 |
| [ClipTextEncode](/nodes/03/CLIPTextEncode.md) ★<br/><code>CLIPTextEncode</code>                         | 条件编码    | 2  | CONDITIONING                         |
| [CLIP文本编码(ControlNet)](/nodes/03/CLIPTextEncodeControlnet.md)<br/><code>CLIPTextEncodeControlnet</code> | 条件修饰    | 3  | CONDITIONING                         |
| [CLIP视觉编码](/nodes/03/CLIPVisionEncode.md) ★<br/><code>CLIPVisionEncode</code>                           | 视觉编码    | 3  | CLIP_VISION_OUTPUT                   |
| [内补模型条件](/nodes/03/InpaintModelConditioning.md) ★<br/><code>InpaintModelConditioning</code>             | 条件修饰    | 6  | CONDITIONING / CONDITIONING / LATENT |
| [规格化视频Latent](/nodes/03/NormalizeVideoLatentStart.md)<br/><code>NormalizeVideoLatentStart</code>        | 潜空间处理   | 3  | LATENT                               |
| [PiD 条件处理](/nodes/03/PiDConditioning.md)<br/><code>PiDConditioning</code>                               | 条件修饰    | 4  | CONDITIONING                         |
| [参考Latent](/nodes/03/ReferenceLatent.md) ★<br/><code>ReferenceLatent</code>                             | 条件修饰    | 2  | CONDITIONING                         |
| [多参考潜空间](/nodes/03/ReferenceMultiLatent.md)<br/><code>ReferenceMultiLatent</code>                       | 条件修饰    | 5  | CONDITIONING / CONDITIONING / LATENT |
| [ReferenceTimbreAudio](/nodes/03/ReferenceTimbreAudio.md)<br/><code>ReferenceTimbreAudio</code>         | 条件修饰    | 2  | CONDITIONING                         |
| [保存条件](/nodes/03/SaveConditioning.md)<br/><code>SaveConditioning</code>                                 | 输出落盘    | 2  | CONDITIONING                         |
| [应用 SeedVR2 条件](/nodes/03/SeedVR2Conditioning.md)<br/><code>SeedVR2Conditioning</code>                  | 条件编码    | 2  | CONDITIONING / CONDITIONING          |
| [应用风格模型](/nodes/03/StyleModelApply.md) ★<br/><code>StyleModelApply</code>                               | 条件修饰    | 5  | CONDITIONING                         |
| [T5Tokenizer设置](/nodes/03/T5TokenizerOptions.md)<br/><code>T5TokenizerOptions</code>                    | CLIP 处理 | 3  | CLIP                                 |
| [unCLIP条件](/nodes/03/unCLIPConditioning.md)<br/><code>unCLIPConditioning</code>                         | 条件修饰    | 4  | CONDITIONING                         |

### 条件编码 · LTXV

<span class="catpath">`model/conditioning/ltxv` · 12 个</span>

| 节点                                                                                                              | 角色   | 参数 | 输出                                            |
| --------------------------------------------------------------------------------------------------------------- | ---- | -- | --------------------------------------------- |
| [获取 IC-LoRA 参数](/nodes/03/GetICLoRAParameters.md)<br/><code>GetICLoRAParameters</code>                          | 功能节点 | 1  | IC_LORA_PARAMETERS                            |
| [LTXV 添加生成的关键帧](/nodes/03/LTXVAddGeneratedKeyframes.md)<br/><code>LTXVAddGeneratedKeyframes</code>              | 条件修饰 | 7  | CONDITIONING / CONDITIONING / LATENT          |
| [LTXV添加指导](/nodes/03/LTXVAddGuide.md)<br/><code>LTXVAddGuide</code>                                             | 条件修饰 | 9  | CONDITIONING / CONDITIONING / LATENT          |
| [LTXV 添加潜空间引导](/nodes/03/LTXVAddLatentGuide.md)<br/><code>LTXVAddLatentGuide</code>                             | 条件修饰 | 8  | CONDITIONING / CONDITIONING / LATENT          |
| [LTXV条件](/nodes/03/LTXVConditioning.md)<br/><code>LTXVConditioning</code>                                       | 条件修饰 | 3  | CONDITIONING / CONDITIONING                   |
| [LTXV裁剪指导](/nodes/03/LTXVCropGuides.md)<br/><code>LTXVCropGuides</code>                                         | 条件修饰 | 3  | CONDITIONING / CONDITIONING / LATENT          |
| [LTXV 时长预测器](/nodes/03/LTXVDurationPredictor.md)<br/><code>LTXVDurationPredictor</code>                         | 数值读取 | 6  | INT / FLOAT                                   |
| [LTXV 将生成的关键帧转为引导](/nodes/03/LTXVGeneratedKeyframesToGuides.md)<br/><code>LTXVGeneratedKeyframesToGuides</code> | 条件修饰 | 7  | CONDITIONING / CONDITIONING / LATENT          |
| [图像到视频（LTXV）](/nodes/03/LTXVImgToVideo.md)<br/><code>LTXVImgToVideo</code>                                      | 图像编码 | 9  | CONDITIONING / CONDITIONING / LATENT          |
| [LTXV图像转视频（原地）](/nodes/03/LTXVImgToVideoInplace.md)<br/><code>LTXVImgToVideoInplace</code>                      | 图像编码 | 5  | LATENT                                        |
| [LTXV 参考音频（ID-LoRA）](/nodes/03/LTXVReferenceAudio.md)<br/><code>LTXVReferenceAudio</code>                       | 模型补丁 | 8  | MODEL / CONDITIONING / CONDITIONING           |
| [LTXV 分离生成的关键帧](/nodes/03/LTXVSeparateGeneratedKeyframes.md)<br/><code>LTXVSeparateGeneratedKeyframes</code>    | 条件修饰 | 4  | CONDITIONING / CONDITIONING / LATENT / LATENT |

### 条件编码 · 条件变换

<span class="catpath">`model/conditioning/transform` · 11 个</span>

| 节点                                                                                                                 | 角色   | 参数 | 输出           |
| ------------------------------------------------------------------------------------------------------------------ | ---- | -- | ------------ |
| [条件平均](/nodes/03/ConditioningAverage.md) ★<br/><code>ConditioningAverage</code>                                    | 条件修饰 | 3  | CONDITIONING |
| [条件合并](/nodes/03/ConditioningCombine.md) ★<br/><code>ConditioningCombine</code>                                    | 条件修饰 | 2  | CONDITIONING |
| [条件连接](/nodes/03/ConditioningConcat.md) ★<br/><code>ConditioningConcat</code>                                      | 条件修饰 | 2  | CONDITIONING |
| [ConditioningMultiply](/nodes/03/ConditioningMultiply.md)<br/><code>ConditioningMultiply</code>                    | 条件修饰 | 2  | CONDITIONING |
| [条件采样区域](/nodes/03/ConditioningSetArea.md) ★<br/><code>ConditioningSetArea</code>                                  | 条件修饰 | 6  | CONDITIONING |
| [条件采样区域（系数）](/nodes/03/ConditioningSetAreaPercentage.md)<br/><code>ConditioningSetAreaPercentage</code>            | 条件修饰 | 6  | CONDITIONING |
| [调节设置区域百分比视频](/nodes/03/ConditioningSetAreaPercentageVideo.md)<br/><code>ConditioningSetAreaPercentageVideo</code> | 条件修饰 | 8  | CONDITIONING |
| [条件采样区域强度](/nodes/03/ConditioningSetAreaStrength.md)<br/><code>ConditioningSetAreaStrength</code>                  | 条件修饰 | 2  | CONDITIONING |
| [条件遮罩](/nodes/03/ConditioningSetMask.md) ★<br/><code>ConditioningSetMask</code>                                    | 条件修饰 | 4  | CONDITIONING |
| [设置条件时间](/nodes/03/ConditioningSetTimestepRange.md) ★<br/><code>ConditioningSetTimestepRange</code>                | 条件修饰 | 3  | CONDITIONING |
| [条件零化](/nodes/03/ConditioningZeroOut.md)<br/><code>ConditioningZeroOut</code>                                      | 条件修饰 | 1  | CONDITIONING |

### 条件编码 · Flux

<span class="catpath">`model/conditioning/flux` · 6 个</span>

| 节点                                                                                                                              | 角色   | 参数 | 输出           |
| ------------------------------------------------------------------------------------------------------------------------------- | ---- | -- | ------------ |
| [ClipTextEncodeFlux](/nodes/03/CLIPTextEncodeFlux.md) ★<br/><code>CLIPTextEncodeFlux</code>                                     | 条件编码 | 4  | CONDITIONING |
| [Flux 布局提示词](/nodes/03/Flux3LayoutPrompt.md)<br/><code>Flux3LayoutPrompt</code>                                                 | 文本工具 | 2  | STRING       |
| [Flux禁用指导](/nodes/03/FluxDisableGuidance.md)<br/><code>FluxDisableGuidance</code>                                               | 条件修饰 | 1  | CONDITIONING |
| [Flux引导](/nodes/03/FluxGuidance.md) ★<br/><code>FluxGuidance</code>                                                             | 条件修饰 | 2  | CONDITIONING |
| [图像缩放为FluxKontext](/nodes/03/FluxKontextImageScale.md)<br/><code>FluxKontextImageScale</code>                                   | 图像处理 | 1  | IMAGE        |
| [FluxKontext多参考潜在方法](/nodes/03/FluxKontextMultiReferenceLatentMethod.md)<br/><code>FluxKontextMultiReferenceLatentMethod</code> | 条件修饰 | 2  | CONDITIONING |

### 条件编码 · TRELLIS

<span class="catpath">`model/conditioning/trellis` · 6 个</span>

| 节点                                                                                                         | 角色   | 参数 | 输出                                   |
| ---------------------------------------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [Pixal3DConditioning](/nodes/03/Pixal3DConditioning.md)<br/><code>Pixal3DConditioning</code>               | 条件编码 | 3  | CONDITIONING / CONDITIONING          |
| [Pixal3D 多视角条件控制](/nodes/03/Pixal3DMultiViewConditioning.md)<br/><code>Pixal3DMultiViewConditioning</code> | 条件编码 | 6  | CONDITIONING / CONDITIONING          |
| [Trellis2Conditioning](/nodes/03/Trellis2Conditioning.md)<br/><code>Trellis2Conditioning</code>            | 条件编码 | 2  | CONDITIONING / CONDITIONING          |
| [Trellis2ShapeStage](/nodes/03/Trellis2ShapeStage.md)<br/><code>Trellis2ShapeStage</code>                  | 条件修饰 | 3  | CONDITIONING / CONDITIONING / LATENT |
| [Trellis2TextureStage](/nodes/03/Trellis2TextureStage.md)<br/><code>Trellis2TextureStage</code>            | 条件修饰 | 3  | CONDITIONING / CONDITIONING / LATENT |
| [Trellis2 上采样阶段](/nodes/03/Trellis2UpsampleStage.md)<br/><code>Trellis2UpsampleStage</code>                | 条件修饰 | 5  | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · Wan · Move

<span class="catpath">`model/conditioning/wan/move` · 6 个</span>

| 节点                                                                                            | 角色   | 参数 | 输出                                   |
| --------------------------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [生成轨道](/nodes/03/GenerateTracks.md)<br/><code>GenerateTracks</code>                           | 跟踪轨迹 | 14 | TRACKS / INT                         |
| [WanMove合并轨道](/nodes/03/WanMoveConcatTrack.md)<br/><code>WanMoveConcatTrack</code>            | 跟踪轨迹 | 2  | TRACKS                               |
| [WanMove坐标到轨道](/nodes/03/WanMoveTracksFromCoords.md)<br/><code>WanMoveTracksFromCoords</code> | 跟踪轨迹 | 2  | TRACKS / INT                         |
| [WanMove轨道到视频](/nodes/03/WanMoveTrackToVideo.md)<br/><code>WanMoveTrackToVideo</code>         | 图像编码 | 11 | CONDITIONING / CONDITIONING / LATENT |
| [WanMove预览轨道](/nodes/03/WanMoveVisualizeTracks.md)<br/><code>WanMoveVisualizeTracks</code>    | 图像处理 | 6  | IMAGE                                |
| [WanTrack视频](/nodes/03/WanTrackToVideo.md)<br/><code>WanTrackToVideo</code>                   | 图像编码 | 12 | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · ControlNet

<span class="catpath">`model/conditioning/controlnet` · 5 个</span>

| 节点                                                                                                                        | 角色            | 参数 | 输出                          |
| ------------------------------------------------------------------------------------------------------------------------- | ------------- | -- | --------------------------- |
| [应用ControlNet（旧版）](/nodes/03/ControlNetApply.md) ★<br/><code>ControlNetApply</code>                                       | 条件修饰          | 4  | CONDITIONING                |
| [应用ControlNet（旧版高级）](/nodes/03/ControlNetApplyAdvanced.md) ★<br/><code>ControlNetApplyAdvanced</code>                     | 条件修饰          | 8  | CONDITIONING / CONDITIONING |
| [应用ControlNet](/nodes/03/ControlNetApplySD3.md)<br/><code>ControlNetApplySD3</code>                                       | 条件修饰          | 8  | CONDITIONING / CONDITIONING |
| [应用ControlNet（阿里妈妈局部重绘）](/nodes/03/ControlNetInpaintingAliMamaApply.md)<br/><code>ControlNetInpaintingAliMamaApply</code> | 条件修饰          | 9  | CONDITIONING / CONDITIONING |
| [设置UnionControlNet类型](/nodes/03/SetUnionControlNetType.md) ★<br/><code>SetUnionControlNetType</code>                      | ControlNet 加载 | 2  | CONTROL_NET                 |

### 条件编码 · 混元视频

<span class="catpath">`model/conditioning/hunyuan video` · 5 个</span>

| 节点                                                                                                                             | 角色   | 参数 | 输出                                   |
| ------------------------------------------------------------------------------------------------------------------------------ | ---- | -- | ------------------------------------ |
| [图像到视频（Hunyuan）](/nodes/03/HunyuanImageToVideo.md)<br/><code>HunyuanImageToVideo</code>                                        | 图像编码 | 8  | CONDITIONING / LATENT                |
| [HunyuanRefinerLatent](/nodes/03/HunyuanRefinerLatent.md)<br/><code>HunyuanRefinerLatent</code>                                | 条件修饰 | 4  | CONDITIONING / CONDITIONING / LATENT |
| [图像到视频（Hunyuan Video 15 ）](/nodes/03/HunyuanVideo15ImageToVideo.md)<br/><code>HunyuanVideo15ImageToVideo</code>                | 图像编码 | 9  | CONDITIONING / CONDITIONING / LATENT |
| [Hunyuan Video 15超分辨率](/nodes/03/HunyuanVideo15SuperResolution.md)<br/><code>HunyuanVideo15SuperResolution</code>              | 图像编码 | 7  | CONDITIONING / CONDITIONING / LATENT |
| [文本编码（Hunyuan视频_图像到视频）](/nodes/03/TextEncodeHunyuanVideo_ImageToVideo.md)<br/><code>TextEncodeHunyuanVideo_ImageToVideo</code> | 条件编码 | 4  | CONDITIONING                         |

### 条件编码 · Qwen-Image

<span class="catpath">`model/conditioning/qwen image` · 4 个</span>

| 节点                                                                                                               | 角色   | 参数 | 输出                                   |
| ---------------------------------------------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [QwenImage21Cache](/nodes/03/QwenImage21Cache.md)<br/><code>QwenImage21Cache</code>                              | 模型补丁 | 3  | MODEL                                |
| [TextEncodeQwenImage21](/nodes/03/TextEncodeQwenImage21.md)<br/><code>TextEncodeQwenImage21</code>               | 条件编码 | 6  | CONDITIONING / CONDITIONING / LATENT |
| [文本编码（QwenImageEdit）](/nodes/03/TextEncodeQwenImageEdit.md)<br/><code>TextEncodeQwenImageEdit</code>             | 条件编码 | 4  | CONDITIONING                         |
| [文本编码（QwenImageEditPlus）](/nodes/03/TextEncodeQwenImageEditPlus.md)<br/><code>TextEncodeQwenImageEditPlus</code> | 条件编码 | 6  | CONDITIONING                         |

### 条件编码 · MiniMax

<span class="catpath">`model/conditioning/minimax` · 3 个</span>

| 节点                                                                                                    | 角色   | 参数 | 输出                    |
| ----------------------------------------------------------------------------------------------------- | ---- | -- | --------------------- |
| [为 MiniMax H3 添加引导](/nodes/03/MiniMaxH3AddGuide.md)<br/><code>MiniMaxH3AddGuide</code>                | 条件修饰 | 7  | CONDITIONING          |
| [MiniMax H3 图像转视频](/nodes/03/MiniMaxH3ImageToVideo.md)<br/><code>MiniMaxH3ImageToVideo</code>         | 图像编码 | 8  | CONDITIONING / LATENT |
| [MiniMax H3 参考转视频](/nodes/03/MiniMaxH3ReferenceToVideo.md)<br/><code>MiniMaxH3ReferenceToVideo</code> | 条件编码 | 12 | CONDITIONING / LATENT |

### 条件编码 · Stable Diffusion

<span class="catpath">`model/conditioning/stable diffusion` · 3 个</span>

| 节点                                                                                                           | 角色   | 参数 | 输出           |
| ------------------------------------------------------------------------------------------------------------ | ---- | -- | ------------ |
| [CLIP文本编码（SD3）](/nodes/03/CLIPTextEncodeSD3.md) ★<br/><code>CLIPTextEncodeSD3</code>                         | 条件编码 | 5  | CONDITIONING |
| [CLIP文本编码（SDXL）](/nodes/03/CLIPTextEncodeSDXL.md) ★<br/><code>CLIPTextEncodeSDXL</code>                      | 条件编码 | 9  | CONDITIONING |
| [CLIP文本编码（SDXLRefiner）](/nodes/03/CLIPTextEncodeSDXLRefiner.md) ★<br/><code>CLIPTextEncodeSDXLRefiner</code> | 条件编码 | 5  | CONDITIONING |

### 条件编码 · Wan

<span class="catpath">`model/conditioning/wan` · 3 个</span>

| 节点                                                                                             | 角色   | 参数 | 输出                                   |
| ---------------------------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [Wan22图像转视频潜变量](/nodes/03/Wan22ImageToVideoLatent.md)<br/><code>Wan22ImageToVideoLatent</code> | 图像编码 | 6  | LATENT                               |
| [Wan首尾帧视频](/nodes/03/WanFirstLastFrameToVideo.md)<br/><code>WanFirstLastFrameToVideo</code>    | 图像编码 | 11 | CONDITIONING / CONDITIONING / LATENT |
| [图像到视频（Wan）](/nodes/03/WanImageToVideo.md)<br/><code>WanImageToVideo</code>                    | 图像编码 | 10 | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · Wan · Animate

<span class="catpath">`model/conditioning/wan/animate` · 3 个</span>

| 节点                                                                                        | 角色   | 参数 | 输出                                                     |
| ----------------------------------------------------------------------------------------- | ---- | -- | ------------------------------------------------------ |
| [WanAnimate2Cache](/nodes/03/WanAnimate2Cache.md)<br/><code>WanAnimate2Cache</code>       | 模型补丁 | 3  | MODEL                                                  |
| [WanAnimate2ToVideo](/nodes/03/WanAnimate2ToVideo.md)<br/><code>WanAnimate2ToVideo</code> | 图像编码 | 18 | CONDITIONING / CONDITIONING / LATENT / INT / INT / INT |
| [Wan动画转视频](/nodes/03/WanAnimateToVideo.md)<br/><code>WanAnimateToVideo</code>             | 条件修饰 | 16 | CONDITIONING / CONDITIONING / LATENT / INT / INT / INT |

### 条件编码 · YuE2

<span class="catpath">`model/conditioning/yue2` · 3 个</span>

| 节点                                                                                            | 角色   | 参数 | 输出                   |
| --------------------------------------------------------------------------------------------- | ---- | -- | -------------------- |
| [SheetSage2 音频转 ABC](/nodes/03/SheetSage2AudioToABC.md)<br/><code>SheetSage2AudioToABC</code> | 文本工具 | 3  | STRING               |
| [YuE2 生成 ABC](/nodes/03/YuE2GenerateABC.md)<br/><code>YuE2GenerateABC</code>                  | 文本工具 | 11 | STRING               |
| [YuE2 生成音乐](/nodes/03/YuE2GenerateMusic.md)<br/><code>YuE2GenerateMusic</code>                | 条件编码 | 12 | CONDITIONING / FLOAT |

### 条件编码 · ACE-Step

<span class="catpath">`model/conditioning/ace` · 2 个</span>

| 节点                                                                                                             | 角色   | 参数 | 输出           |
| -------------------------------------------------------------------------------------------------------------- | ---- | -- | ------------ |
| [文本音频编码（AceStep）](/nodes/03/TextEncodeAceStepAudio.md)<br/><code>TextEncodeAceStepAudio</code>                 | 条件编码 | 4  | CONDITIONING |
| [TextEncodeAceStepAudio1.5](/nodes/03/TextEncodeAceStepAudio1.5.md)<br/><code>TextEncodeAceStepAudio1.5</code> | 条件编码 | 15 | CONDITIONING |

### 条件编码 · Cosmos

<span class="catpath">`model/conditioning/cosmos` · 2 个</span>

| 节点                                                                                                                             | 角色   | 参数 | 输出     |
| ------------------------------------------------------------------------------------------------------------------------------ | ---- | -- | ------ |
| [图像到视频Latent（Cosmos）](/nodes/03/CosmosImageToVideoLatent.md)<br/><code>CosmosImageToVideoLatent</code>                         | 图像编码 | 7  | LATENT |
| [图像到视频Latent（CosmosPredict2）](/nodes/03/CosmosPredict2ImageToVideoLatent.md)<br/><code>CosmosPredict2ImageToVideoLatent</code> | 图像编码 | 7  | LATENT |

### 条件编码 · HiDream

<span class="catpath">`model/conditioning/hidream` · 2 个</span>

| 节点                                                                                                 | 角色   | 参数 | 输出                          |
| -------------------------------------------------------------------------------------------------- | ---- | -- | --------------------------- |
| [CLIP文本编码（HiDream）](/nodes/03/CLIPTextEncodeHiDream.md)<br/><code>CLIPTextEncodeHiDream</code>     | 条件编码 | 5  | CONDITIONING                |
| [HiDream-O1 参考图像](/nodes/03/HiDreamO1ReferenceImages.md)<br/><code>HiDreamO1ReferenceImages</code> | 条件修饰 | 3  | CONDITIONING / CONDITIONING |

### 条件编码 · 混元 3D

<span class="catpath">`model/conditioning/hunyuan 3d` · 2 个</span>

| 节点                                                                                                                  | 角色   | 参数 | 输出                          |
| ------------------------------------------------------------------------------------------------------------------- | ---- | -- | --------------------------- |
| [Hunyuan3Dv2条件](/nodes/03/Hunyuan3Dv2Conditioning.md)<br/><code>Hunyuan3Dv2Conditioning</code>                      | 条件编码 | 1  | CONDITIONING / CONDITIONING |
| [Hunyuan3Dv2条件多视角](/nodes/03/Hunyuan3Dv2ConditioningMultiView.md)<br/><code>Hunyuan3Dv2ConditioningMultiView</code> | 条件编码 | 4  | CONDITIONING / CONDITIONING |

### 条件编码 · Kandinsky

<span class="catpath">`model/conditioning/kandinsky` · 2 个</span>

| 节点                                                                                                      | 角色   | 参数 | 输出                                            |
| ------------------------------------------------------------------------------------------------------- | ---- | -- | --------------------------------------------- |
| [CLIP文本编码（Kandinsky5）](/nodes/03/CLIPTextEncodeKandinsky5.md)<br/><code>CLIPTextEncodeKandinsky5</code> | 条件编码 | 3  | CONDITIONING                                  |
| [图像到视频（Kandinsky5）](/nodes/03/Kandinsky5ImageToVideo.md)<br/><code>Kandinsky5ImageToVideo</code>        | 图像编码 | 8  | CONDITIONING / CONDITIONING / LATENT / LATENT |

### 条件编码 · Stable Zero123

<span class="catpath">`model/conditioning/stable zero123` · 2 个</span>

| 节点                                                                                                                         | 角色   | 参数 | 输出                                   |
| -------------------------------------------------------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [StableZero123条件](/nodes/03/StableZero123_Conditioning.md)<br/><code>StableZero123_Conditioning</code>                     | 图像编码 | 8  | CONDITIONING / CONDITIONING / LATENT |
| [StableZero123条件_批处理](/nodes/03/StableZero123_Conditioning_Batched.md)<br/><code>StableZero123_Conditioning_Batched</code> | 图像编码 | 10 | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · TripoSplat

<span class="catpath">`model/conditioning/triposplat` · 2 个</span>

| 节点                                                                                                    | 角色   | 参数 | 输出                                   |
| ----------------------------------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [TripoSplat 条件编码](/nodes/03/TripoSplatConditioning.md)<br/><code>TripoSplatConditioning</code>        | 图像编码 | 3  | CONDITIONING / CONDITIONING / LATENT |
| [TripoSplat 预处理图像](/nodes/03/TripoSplatPreprocessImage.md)<br/><code>TripoSplatPreprocessImage</code> | 图像处理 | 4  | IMAGE                                |

### 条件编码 · Wan · Camera

<span class="catpath">`model/conditioning/wan/camera` · 2 个</span>

| 节点                                                                                    | 角色   | 参数 | 输出                                     |
| ------------------------------------------------------------------------------------- | ---- | -- | -------------------------------------- |
| [Wan相机嵌入](/nodes/03/WanCameraEmbedding.md)<br/><code>WanCameraEmbedding</code>        | 数值读取 | 9  | WAN_CAMERA_EMBEDDING / INT / INT / INT |
| [万相机图像转视频](/nodes/03/WanCameraImageToVideo.md)<br/><code>WanCameraImageToVideo</code> | 图像编码 | 10 | CONDITIONING / CONDITIONING / LATENT   |

### 条件编码 · Wan · Dancer

<span class="catpath">`model/conditioning/wan/dancer` · 2 个</span>

| 节点                                                                                              | 角色   | 参数 | 输出                                   |
| ----------------------------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [WanDancerEncodeAudio](/nodes/03/WanDancerEncodeAudio.md)<br/><code>WanDancerEncodeAudio</code> | 文本工具 | 3  | AUDIO_ENCODER_OUTPUT / STRING        |
| [WanDancerVideo](/nodes/03/WanDancerVideo.md)<br/><code>WanDancerVideo</code>                   | 条件修饰 | 11 | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · Wan · Fun Control

<span class="catpath">`model/conditioning/wan/fun control` · 2 个</span>

| 节点                                                                                               | 角色   | 参数 | 输出                                   |
| ------------------------------------------------------------------------------------------------ | ---- | -- | ------------------------------------ |
| [Wan22FunControl视频](/nodes/03/Wan22FunControlToVideo.md)<br/><code>Wan22FunControlToVideo</code> | 图像编码 | 9  | CONDITIONING / CONDITIONING / LATENT |
| [WanFunControl视频](/nodes/03/WanFunControlToVideo.md)<br/><code>WanFunControlToVideo</code>       | 图像编码 | 10 | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · Wan · SCAIL

<span class="catpath">`model/conditioning/wan/scail` · 2 个</span>

| 节点                                                                                   | 角色   | 参数 | 输出                                         |
| ------------------------------------------------------------------------------------ | ---- | -- | ------------------------------------------ |
| [创建 SCAIL-2 彩色掩码](/nodes/03/SCAIL2ColoredMask.md)<br/><code>SCAIL2ColoredMask</code> | 图像处理 | 5  | IMAGE / IMAGE                              |
| [WanSCAILToVideo](/nodes/03/WanSCAILToVideo.md)<br/><code>WanSCAILToVideo</code>     | 图像编码 | 19 | CONDITIONING / CONDITIONING / LATENT / INT |

### 条件编码 · Wan · Sound

<span class="catpath">`model/conditioning/wan/sound` · 2 个</span>

| 节点                                                                                                       | 角色   | 参数 | 输出                                   |
| -------------------------------------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [图像到视频（WanSound）](/nodes/03/WanSoundImageToVideo.md)<br/><code>WanSoundImageToVideo</code>               | 图像编码 | 11 | CONDITIONING / CONDITIONING / LATENT |
| [图像到视频扩展（WanSound）](/nodes/03/WanSoundImageToVideoExtend.md)<br/><code>WanSoundImageToVideoExtend</code> | 图像编码 | 8  | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · 自回归视频

<span class="catpath">`model/conditioning/autoregressive` · 1 个</span>

| 节点                                                                | 角色   | 参数 | 输出             |
| ----------------------------------------------------------------- | ---- | -- | -------------- |
| [ARVideoI2V](/nodes/03/ARVideoI2V.md)<br/><code>ARVideoI2V</code> | 图像编码 | 7  | MODEL / LATENT |

### 条件编码 · Bernini

<span class="catpath">`model/conditioning/bernini` · 1 个</span>

| 节点                                                                                           | 角色   | 参数 | 输出                                   |
| -------------------------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [BerniniConditioning](/nodes/03/BerniniConditioning.md)<br/><code>BerniniConditioning</code> | 图像编码 | 11 | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · Boogu

<span class="catpath">`model/conditioning/boogu` · 1 个</span>

| 节点                                                                                           | 角色   | 参数 | 输出                          |
| -------------------------------------------------------------------------------------------- | ---- | -- | --------------------------- |
| [TextEncodeBooguEdit](/nodes/03/TextEncodeBooguEdit.md)<br/><code>TextEncodeBooguEdit</code> | 条件编码 | 5  | CONDITIONING / CONDITIONING |

### 条件编码 · GLIGEN

<span class="catpath">`model/conditioning/gligen` · 1 个</span>

| 节点                                                                                   | 角色   | 参数 | 输出           |
| ------------------------------------------------------------------------------------ | ---- | -- | ------------ |
| [GLIGEN文本框应用](/nodes/03/GLIGENTextBoxApply.md) ★<br/><code>GLIGENTextBoxApply</code> | 条件修饰 | 8  | CONDITIONING |

### 条件编码 · 混元图像

<span class="catpath">`model/conditioning/hunyuan image` · 1 个</span>

| 节点                                                                                                          | 角色   | 参数 | 输出           |
| ----------------------------------------------------------------------------------------------------------- | ---- | -- | ------------ |
| [ClipTextEncodeHunyuanDit](/nodes/03/CLIPTextEncodeHunyuanDiT.md)<br/><code>CLIPTextEncodeHunyuanDiT</code> | 条件编码 | 3  | CONDITIONING |

### 条件编码 · InstructPix2Pix

<span class="catpath">`model/conditioning/instructpix2pix` · 1 个</span>

| 节点                                                                                                            | 角色   | 参数 | 输出                                   |
| ------------------------------------------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [InstructPixToPix条件](/nodes/03/InstructPixToPixConditioning.md)<br/><code>InstructPixToPixConditioning</code> | 图像编码 | 4  | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · JoyImage

<span class="catpath">`model/conditioning/joyimage` · 1 个</span>

| 节点                                                                                                    | 角色   | 参数 | 输出           |
| ----------------------------------------------------------------------------------------------------- | ---- | -- | ------------ |
| [TextEncodeJoyImageEdit](/nodes/03/TextEncodeJoyImageEdit.md)<br/><code>TextEncodeJoyImageEdit</code> | 条件编码 | 4  | CONDITIONING |

### 条件编码 · Lotus

<span class="catpath">`model/conditioning/lotus` · 1 个</span>

| 节点                                                                           | 角色   | 参数 | 输出           |
| ---------------------------------------------------------------------------- | ---- | -- | ------------ |
| [Lotus条件](/nodes/03/LotusConditioning.md)<br/><code>LotusConditioning</code> | 条件编码 | 0  | CONDITIONING |

### 条件编码 · Lumina

<span class="catpath">`model/conditioning/lumina` · 1 个</span>

| 节点                                                                                             | 角色   | 参数 | 输出           |
| ---------------------------------------------------------------------------------------------- | ---- | -- | ------------ |
| [CLIP文本编码（Lumina2）](/nodes/03/CLIPTextEncodeLumina2.md)<br/><code>CLIPTextEncodeLumina2</code> | 条件编码 | 3  | CONDITIONING |

### 条件编码 · Mage

<span class="catpath">`model/conditioning/mage` · 1 个</span>

| 节点                                                                                                    | 角色   | 参数 | 输出                                   |
| ----------------------------------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [TextEncodeMageFlowEdit](/nodes/03/TextEncodeMageFlowEdit.md)<br/><code>TextEncodeMageFlowEdit</code> | 条件编码 | 8  | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · Ming

<span class="catpath">`model/conditioning/ming image` · 1 个</span>

| 节点                                                                                                           | 角色   | 参数 | 输出           |
| ------------------------------------------------------------------------------------------------------------ | ---- | -- | ------------ |
| [Text Encode Ming Image Edit](/nodes/03/TextEncodeMingImageEdit.md)<br/><code>TextEncodeMingImageEdit</code> | 条件编码 | 4  | CONDITIONING |

### 条件编码 · MiniMax 音乐

<span class="catpath">`model/conditioning/minimax music` · 1 个</span>

| 节点                                                                                                   | 角色   | 参数 | 输出                   |
| ---------------------------------------------------------------------------------------------------- | ---- | -- | -------------------- |
| [MiniMax Music3 文本编码](/nodes/03/MiniMaxMusic3TextEncode.md)<br/><code>MiniMaxMusic3TextEncode</code> | 条件编码 | 7  | CONDITIONING / FLOAT |

### 条件编码 · MOSS

<span class="catpath">`model/conditioning/moss_image` · 1 个</span>

| 节点                                                                                      | 角色   | 参数 | 输出     |
| --------------------------------------------------------------------------------------- | ---- | -- | ------ |
| [MOSS 布局提示词](/nodes/03/MOSSImageLayoutPrompt.md)<br/><code>MOSSImageLayoutPrompt</code> | 文本工具 | 5  | STRING |

### 条件编码 · PhotoMaker

<span class="catpath">`model/conditioning/photomaker` · 1 个</span>

| 节点                                                                                | 角色   | 参数 | 输出           |
| --------------------------------------------------------------------------------- | ---- | -- | ------------ |
| [PhotoMaker编码](/nodes/03/PhotoMakerEncode.md) ★<br/><code>PhotoMakerEncode</code> | 条件编码 | 4  | CONDITIONING |

### 条件编码 · PixArt

<span class="catpath">`model/conditioning/pixart` · 1 个</span>

| 节点                                                                                                         | 角色   | 参数 | 输出           |
| ---------------------------------------------------------------------------------------------------------- | ---- | -- | ------------ |
| [CLIP文本编码（PixArtAlpha）](/nodes/03/CLIPTextEncodePixArtAlpha.md)<br/><code>CLIPTextEncodePixArtAlpha</code> | 条件编码 | 4  | CONDITIONING |

### 条件编码 · Stable Audio

<span class="catpath">`model/conditioning/stable audio` · 1 个</span>

| 节点                                                                                             | 角色   | 参数 | 输出                          |
| ---------------------------------------------------------------------------------------------- | ---- | -- | --------------------------- |
| [StableAudio条件](/nodes/03/ConditioningStableAudio.md)<br/><code>ConditioningStableAudio</code> | 条件修饰 | 4  | CONDITIONING / CONDITIONING |

### 条件编码 · Stable Cascade

<span class="catpath">`model/conditioning/stable cascade` · 1 个</span>

| 节点                                                                                                                         | 角色   | 参数 | 输出           |
| -------------------------------------------------------------------------------------------------------------------------- | ---- | -- | ------------ |
| [Stable Cascade_B阶段_条件](/nodes/03/StableCascade_StageB_Conditioning.md)<br/><code>StableCascade_StageB_Conditioning</code> | 条件修饰 | 2  | CONDITIONING |

### 条件编码 · Stable Diffusion Upscaler

<span class="catpath">`model/conditioning/stable diffusion upscaler` · 1 个</span>

| 节点                                                                                             | 角色   | 参数 | 输出                                   |
| ---------------------------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [SD_4X放大条件](/nodes/03/SD_4XUpscale_Conditioning.md)<br/><code>SD_4XUpscale_Conditioning</code> | 图像编码 | 5  | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · Stable Video Diffusion

<span class="catpath">`model/conditioning/stable video` · 1 个</span>

| 节点                                                                                               | 角色   | 参数 | 输出                                   |
| ------------------------------------------------------------------------------------------------ | ---- | -- | ------------------------------------ |
| [SVD_img2vid条件](/nodes/03/SVD_img2vid_Conditioning.md)<br/><code>SVD_img2vid_Conditioning</code> | 图像编码 | 9  | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · SV3D

<span class="catpath">`model/conditioning/stable video 3d` · 1 个</span>

| 节点                                                                          | 角色   | 参数 | 输出                                   |
| --------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [SV3D条件](/nodes/03/SV3D_Conditioning.md)<br/><code>SV3D_Conditioning</code> | 图像编码 | 7  | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · VOID

<span class="catpath">`model/conditioning/void` · 1 个</span>

| 节点                                                                                                       | 角色   | 参数 | 输出                                   |
| -------------------------------------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [VOIDInpaintConditioning](/nodes/03/VOIDInpaintConditioning.md)<br/><code>VOIDInpaintConditioning</code> | 条件修饰 | 9  | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · Wan · Fun Inpaint

<span class="catpath">`model/conditioning/wan/fun inpaint` · 1 个</span>

| 节点                                                                                         | 角色   | 参数 | 输出                                   |
| ------------------------------------------------------------------------------------------ | ---- | -- | ------------------------------------ |
| [WanFunInpaint视频](/nodes/03/WanFunInpaintToVideo.md)<br/><code>WanFunInpaintToVideo</code> | 图像编码 | 10 | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · Wan · Humo

<span class="catpath">`model/conditioning/wan/humo` · 1 个</span>

| 节点                                                                                | 角色   | 参数 | 输出                                   |
| --------------------------------------------------------------------------------- | ---- | -- | ------------------------------------ |
| [万虎魔图像转视频](/nodes/03/WanHuMoImageToVideo.md)<br/><code>WanHuMoImageToVideo</code> | 图像编码 | 9  | CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · Wan · Infinite Talk

<span class="catpath">`model/conditioning/wan/infinite talk` · 1 个</span>

| 节点                                                                                                    | 角色   | 参数 | 输出                                                 |
| ----------------------------------------------------------------------------------------------------- | ---- | -- | -------------------------------------------------- |
| [WanInfiniteTalkToVideo](/nodes/03/WanInfiniteTalkToVideo.md)<br/><code>WanInfiniteTalkToVideo</code> | 图像编码 | 15 | MODEL / CONDITIONING / CONDITIONING / LATENT / INT |

### 条件编码 · Wan · Phantom Subject

<span class="catpath">`model/conditioning/wan/phantom subject` · 1 个</span>

| 节点                                                                                                 | 角色   | 参数 | 输出                                                  |
| -------------------------------------------------------------------------------------------------- | ---- | -- | --------------------------------------------------- |
| [WanPhantom主体转视频](/nodes/03/WanPhantomSubjectToVideo.md)<br/><code>WanPhantomSubjectToVideo</code> | 图像编码 | 8  | CONDITIONING / CONDITIONING / CONDITIONING / LATENT |

### 条件编码 · Wan · Vace

<span class="catpath">`model/conditioning/wan/vace` · 1 个</span>

| 节点                                                                       | 角色   | 参数 | 输出                                         |
| ------------------------------------------------------------------------ | ---- | -- | ------------------------------------------ |
| [WanVace视频](/nodes/03/WanVaceToVideo.md)<br/><code>WanVaceToVideo</code> | 条件修饰 | 11 | CONDITIONING / CONDITIONING / LATENT / INT |

### 条件编码 · Z-Image

<span class="catpath">`model/conditioning/z-image` · 1 个</span>

| 节点                                                                                              | 角色   | 参数 | 输出           |
| ----------------------------------------------------------------------------------------------- | ---- | -- | ------------ |
| [TextEncodeZImageOmni](/nodes/03/TextEncodeZImageOmni.md)<br/><code>TextEncodeZImageOmni</code> | 条件编码 | 8  | CONDITIONING |

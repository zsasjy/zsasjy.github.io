> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 12 高级与实验

这一章的节点默认不出现「标准答案」：钩子系统、引导增强、注意力实验、多卡、以及尚未进入稳定分类的新节点。用它们之前，先确认基础链路已经跑通并能复现。

## 关联工作流

### Flux 工作流（分离加载）

![Flux 工作流（分离加载）](/svg/wf-flux.svg)

<p class="figcap">Flux 走「UNETLoader + DualCLIPLoader + VAELoader」三件套，提示词用 CLIPTextEncodeFlux（t5 写长句），引导强度交给 FluxGuidance，采样器 cfg 保持 1.0。</p>

## 本章节点分布

| 分类                                   | 中文名                         | 节点数 |
| ------------------------------------ | --------------------------- | --- |
| `experimental`                       | 实验性                         | 11  |
| `advanced/guidance`                  | 高级 · 引导增强                   | 9   |
| `advanced/hooks/cond pair`           | 高级 · 双路条件钩子                 | 4   |
| `advanced/hooks/create`              | 高级 · 创建钩子                   | 4   |
| `advanced/hooks/scheduling`          | 高级 · 钩子时序                   | 4   |
| `advanced/multigpu`                  | 高级 · 多卡                     | 4   |
| `experimental/attention_experiments` | 实验性 · Attention_Experiments | 4   |
| `advanced/debug`                     | 高级 · 调试与缓存                  | 3   |
| `advanced/hooks/combine`             | 高级 · 钩子组合                   | 3   |
| `advanced/hooks/cond single`         | 高级 · 单路条件钩子                 | 3   |
| \`\`                                 | 未分类                         | 1   |
| `advanced/hooks`                     | 高级 · 钩子                     | 1   |
| `advanced/hooks/clip`                | 高级 · CLIP 钩子                | 1   |
| `experimental/stable cascade`        | 实验性 · Stable Cascade        | 1   |

## 节点清单

### 实验性

<span class="catpath">`experimental` · 11 个</span>

| 节点                                                                                                       | 角色    | 参数 | 输出      |
| -------------------------------------------------------------------------------------------------------- | ----- | -- | ------- |
| [差异扩散DifferentialDiffusion](/nodes/12/DifferentialDiffusion.md) ★<br/><code>DifferentialDiffusion</code> | 模型补丁  | 2  | MODEL   |
| [Flux KV 缓存](/nodes/12/FluxKVCache.md)<br/><code>FluxKVCache</code>                                      | 模型补丁  | 1  | MODEL   |
| [FreSca](/nodes/12/FreSca.md)<br/><code>FreSca</code>                                                    | 模型补丁  | 4  | MODEL   |
| [混合Latent](/nodes/12/LatentBlend.md)<br/><code>LatentBlend</code>                                        | 潜空间处理 | 3  | LATENT  |
| [保存LoRA](/nodes/12/LoraSave.md) ★<br/><code>LoraSave</code>                                              | 输出落盘  | 6  | —       |
| [真寻太可爱了，她应该有个更好的引导功能！！(。・ω・。)](/nodes/12/Mahiro.md)<br/><code>Mahiro</code>                              | 模型补丁  | 1  | MODEL   |
| [Perp-Neg（已弃用，使用PerpNegGuider）](/nodes/12/PerpNeg.md)<br/><code>PerpNeg</code>                           | 模型补丁  | 3  | MODEL   |
| [PerpNeg引导器](/nodes/12/PerpNegGuider.md)<br/><code>PerpNegGuider</code>                                  | 引导器   | 6  | GUIDER  |
| [EuleCFG++采样器](/nodes/12/SamplerEulerCFGpp.md)<br/><code>SamplerEulerCFGpp</code>                        | 采样器对象 | 1  | SAMPLER |
| [SAG自注意力引导](/nodes/12/SelfAttentionGuidance.md) ★<br/><code>SelfAttentionGuidance</code>                 | 模型补丁  | 3  | MODEL   |
| [Torch编译模型](/nodes/12/TorchCompileModel.md) ★<br/><code>TorchCompileModel</code>                         | 模型补丁  | 2  | MODEL   |

### 高级 · 引导增强

<span class="catpath">`advanced/guidance` · 9 个</span>

| 节点                                                                                                    | 角色   | 参数 | 输出    |
| ----------------------------------------------------------------------------------------------------- | ---- | -- | ----- |
| [CFG归一化](/nodes/12/CFGNorm.md)<br/><code>CFGNorm</code>                                               | 模型补丁 | 3  | MODEL |
| [CFGZeroStar](/nodes/12/CFGZeroStar.md)<br/><code>CFGZeroStar</code>                                  | 模型补丁 | 1  | MODEL |
| [LTXV 模态引导（音视频耦合）](/nodes/12/LTXVModalityGuidance.md)<br/><code>LTXVModalityGuidance</code>           | 模型补丁 | 4  | MODEL |
| [LTXV 时空引导（STG）](/nodes/12/LTXVSpatioTemporalGuidance.md)<br/><code>LTXVSpatioTemporalGuidance</code> | 模型补丁 | 5  | MODEL |
| [归一化注意力引导](/nodes/12/NAGuidance.md)<br/><code>NAGuidance</code>                                       | 模型补丁 | 4  | MODEL |
| [跳过层引导（DiT）](/nodes/12/SkipLayerGuidanceDiT.md)<br/><code>SkipLayerGuidanceDiT</code>                 | 模型补丁 | 7  | MODEL |
| [跳过层引导（DiT简化）](/nodes/12/SkipLayerGuidanceDiTSimple.md)<br/><code>SkipLayerGuidanceDiTSimple</code>   | 模型补丁 | 5  | MODEL |
| [跳过层引导（SD3）](/nodes/12/SkipLayerGuidanceSD3.md)<br/><code>SkipLayerGuidanceSD3</code>                 | 模型补丁 | 5  | MODEL |
| [切向阻尼CFG](/nodes/12/TCFG.md)<br/><code>TCFG</code>                                                    | 模型补丁 | 1  | MODEL |

### 高级 · 双路条件钩子

<span class="catpath">`advanced/hooks/cond pair` · 4 个</span>

| 节点                                                                                                                         | 角色   | 参数 | 输出                          |
| -------------------------------------------------------------------------------------------------------------------------- | ---- | -- | --------------------------- |
| [条件对合并](/nodes/12/PairConditioningCombine.md)<br/><code>PairConditioningCombine</code>                                     | 条件修饰 | 4  | CONDITIONING / CONDITIONING |
| [双路条件默认合并](/nodes/12/PairConditioningSetDefaultCombine.md)<br/><code>PairConditioningSetDefaultCombine</code>              | 条件修饰 | 5  | CONDITIONING / CONDITIONING |
| [条件对设置属性](/nodes/12/PairConditioningSetProperties.md)<br/><code>PairConditioningSetProperties</code>                       | 条件修饰 | 7  | CONDITIONING / CONDITIONING |
| [条件对设置属性合并](/nodes/12/PairConditioningSetPropertiesAndCombine.md)<br/><code>PairConditioningSetPropertiesAndCombine</code> | 条件修饰 | 9  | CONDITIONING / CONDITIONING |

### 高级 · 创建钩子

<span class="catpath">`advanced/hooks/create` · 4 个</span>

| 节点                                                                                                              | 角色 | 参数 | 输出    |
| --------------------------------------------------------------------------------------------------------------- | -- | -- | ----- |
| [创建约束LoRA](/nodes/12/CreateHookLora.md)<br/><code>CreateHookLora</code>                                         | 钩子 | 4  | HOOKS |
| [创建约束LoRA（仅模型）](/nodes/12/CreateHookLoraModelOnly.md)<br/><code>CreateHookLoraModelOnly</code>                  | 钩子 | 3  | HOOKS |
| [创建约束模型为LoRA](/nodes/12/CreateHookModelAsLora.md)<br/><code>CreateHookModelAsLora</code>                        | 钩子 | 4  | HOOKS |
| [创建约束模型为LoRA（仅模型）](/nodes/12/CreateHookModelAsLoraModelOnly.md)<br/><code>CreateHookModelAsLoraModelOnly</code> | 钩子 | 3  | HOOKS |

### 高级 · 钩子时序

<span class="catpath">`advanced/hooks/scheduling` · 4 个</span>

| 节点                                                                                                         | 角色    | 参数 | 输出             |
| ---------------------------------------------------------------------------------------------------------- | ----- | -- | -------------- |
| [创建约束关键帧](/nodes/12/CreateHookKeyframe.md)<br/><code>CreateHookKeyframe</code>                             | 钩子关键帧 | 3  | HOOK_KEYFRAMES |
| [从浮点数创建约束关键帧](/nodes/12/CreateHookKeyframesFromFloats.md)<br/><code>CreateHookKeyframesFromFloats</code>   | 钩子关键帧 | 5  | HOOK_KEYFRAMES |
| [创建约束关键帧插值](/nodes/12/CreateHookKeyframesInterpolated.md)<br/><code>CreateHookKeyframesInterpolated</code> | 钩子关键帧 | 8  | HOOK_KEYFRAMES |
| [设置约束关键帧](/nodes/12/SetHookKeyframes.md)<br/><code>SetHookKeyframes</code>                                 | 钩子    | 2  | HOOKS          |

### 高级 · 多卡

<span class="catpath">`advanced/multigpu` · 4 个</span>

| 节点                                                                                 | 角色      | 参数 | 输出    |
| ---------------------------------------------------------------------------------- | ------- | -- | ----- |
| [多GPU CFG 拆分](/nodes/12/MultiGPU_WorkUnits.md)<br/><code>MultiGPU_WorkUnits</code> | 模型补丁    | 2  | MODEL |
| [选择 CLIP 设备](/nodes/12/SelectCLIPDevice.md)<br/><code>SelectCLIPDevice</code>      | CLIP 处理 | 2  | CLIP  |
| [选择模型设备](/nodes/12/SelectModelDevice.md)<br/><code>SelectModelDevice</code>        | 模型补丁    | 2  | MODEL |
| [选择VAE设备](/nodes/12/SelectVAEDevice.md)<br/><code>SelectVAEDevice</code>           | VAE 加载  | 2  | VAE   |

### 实验性 · Attention_Experiments

<span class="catpath">`experimental/attention_experiments` · 4 个</span>

| 节点                                                                                                       | 角色      | 参数 | 输出    |
| -------------------------------------------------------------------------------------------------------- | ------- | -- | ----- |
| [CLIP注意力相乘](/nodes/12/CLIPAttentionMultiply.md)<br/><code>CLIPAttentionMultiply</code>                   | CLIP 处理 | 5  | CLIP  |
| [UNet交叉注意力乘数](/nodes/12/UNetCrossAttentionMultiply.md)<br/><code>UNetCrossAttentionMultiply</code>       | 模型补丁    | 5  | MODEL |
| [UNet自注意力乘数](/nodes/12/UNetSelfAttentionMultiply.md)<br/><code>UNetSelfAttentionMultiply</code>          | 模型补丁    | 5  | MODEL |
| [UNet时间注意力乘数](/nodes/12/UNetTemporalAttentionMultiply.md)<br/><code>UNetTemporalAttentionMultiply</code> | 模型补丁    | 5  | MODEL |

### 高级 · 调试与缓存

<span class="catpath">`advanced/debug` · 3 个</span>

| 节点                                                                             | 角色   | 参数 | 输出    |
| ------------------------------------------------------------------------------ | ---- | -- | ----- |
| [EasyCache](/nodes/12/EasyCache.md)<br/><code>EasyCache</code>                 | 模型补丁 | 5  | MODEL |
| [惰性缓存](/nodes/12/LazyCache.md)<br/><code>LazyCache</code>                      | 模型补丁 | 5  | MODEL |
| [模型计算Dtype](/nodes/12/ModelComputeDtype.md)<br/><code>ModelComputeDtype</code> | 模型补丁 | 2  | MODEL |

### 高级 · 钩子组合

<span class="catpath">`advanced/hooks/combine` · 3 个</span>

| 节点                                                                     | 角色 | 参数 | 输出    |
| ---------------------------------------------------------------------- | -- | -- | ----- |
| [组合钩子（2 路）](/nodes/12/CombineHooks2.md)<br/><code>CombineHooks2</code> | 钩子 | 2  | HOOKS |
| [组合钩子（4 路）](/nodes/12/CombineHooks4.md)<br/><code>CombineHooks4</code> | 钩子 | 4  | HOOKS |
| [组合钩子（8 路）](/nodes/12/CombineHooks8.md)<br/><code>CombineHooks8</code> | 钩子 | 8  | HOOKS |

### 高级 · 单路条件钩子

<span class="catpath">`advanced/hooks/cond single` · 3 个</span>

| 节点                                                                                                                | 角色   | 参数 | 输出           |
| ----------------------------------------------------------------------------------------------------------------- | ---- | -- | ------------ |
| [条件默认合并](/nodes/12/ConditioningSetDefaultCombine.md)<br/><code>ConditioningSetDefaultCombine</code>               | 条件修饰 | 3  | CONDITIONING |
| [条件设置属性](/nodes/12/ConditioningSetProperties.md)<br/><code>ConditioningSetProperties</code>                       | 条件修饰 | 6  | CONDITIONING |
| [条件设置属性合并](/nodes/12/ConditioningSetPropertiesAndCombine.md)<br/><code>ConditioningSetPropertiesAndCombine</code> | 条件修饰 | 7  | CONDITIONING |

### 未分类

<span class="catpath">\`\` · 1 个</span>

| 节点                                                                | 角色   | 参数 | 输出    |
| ----------------------------------------------------------------- | ---- | -- | ----- |
| [Wan块置换](/nodes/12/wanBlockSwap.md)<br/><code>wanBlockSwap</code> | 模型补丁 | 1  | MODEL |

### 高级 · 钩子

<span class="catpath">`advanced/hooks` · 1 个</span>

| 节点                                                                                            | 角色   | 参数 | 输出                                                  |
| --------------------------------------------------------------------------------------------- | ---- | -- | --------------------------------------------------- |
| [条件间隔范围](/nodes/12/ConditioningTimestepsRange.md)<br/><code>ConditioningTimestepsRange</code> | 功能节点 | 2  | TIMESTEPS_RANGE / TIMESTEPS_RANGE / TIMESTEPS_RANGE |

### 高级 · CLIP 钩子

<span class="catpath">`advanced/hooks/clip` · 1 个</span>

| 节点                                                                  | 角色      | 参数 | 输出   |
| ------------------------------------------------------------------- | ------- | -- | ---- |
| [设置CLIP约束](/nodes/12/SetClipHooks.md)<br/><code>SetClipHooks</code> | CLIP 处理 | 4  | CLIP |

### 实验性 · Stable Cascade

<span class="catpath">`experimental/stable cascade` · 1 个</span>

| 节点                                                                                                                                             | 角色   | 参数 | 输出                      |
| ---------------------------------------------------------------------------------------------------------------------------------------------- | ---- | -- | ----------------------- |
| [Stable Cascade_超分辨率ControlNet](/nodes/12/StableCascade_SuperResolutionControlnet.md)<br/><code>StableCascade_SuperResolutionControlnet</code> | 图像编码 | 2  | IMAGE / LATENT / LATENT |

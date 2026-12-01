> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 02 采样与引导

采样是整条链唯一真正「画图」的环节：模型在每个时间步预测噪声并减去它，几十步之后噪声变成画面。这一章分三层：KSampler 这类一体化采样器、KSamplerAdvanced / SamplerCustom 这类可分段流程，以及采样器对象、调度器、引导器、噪声源这些「零件」——后者只有搭自定义流程时才需要。

## 关联工作流

### 两段式采样放大（Hires Fix）

![两段式采样放大（Hires Fix）](/svg/wf-upscale.svg)

<p class="figcap">先用 KSamplerAdvanced 跑前半段并保留残余噪声，LatentUpscale 放大后接着跑后半段，最后一次性解码。相比「出图后再放大」，这种方式细节是模型重新画的。</p>

## 本章节点分布

| 分类                          | 中文名        | 节点数 |
| --------------------------- | ---------- | --- |
| `model/sampling/samplers`   | 采样 · 采样器对象 | 16  |
| `model/sampling/schedulers` | 采样 · 调度器   | 14  |
| `model/sampling/guiders`    | 采样 · 引导器   | 8   |
| `model/sampling/sigmas`     | 采样 · 噪声调度表 | 7   |
| `model/sampling/custom`     | 采样 · 自定义流程 | 3   |
| `model/sampling/noise`      | 采样 · 噪声源   | 3   |
| `model/sampling`            | 采样         | 2   |

## 节点清单

### 采样 · 采样器对象

<span class="catpath">`model/sampling/samplers` · 16 个</span>

| 节点                                                                                                            | 角色    | 参数 | 输出      |
| ------------------------------------------------------------------------------------------------------------- | ----- | -- | ------- |
| [K采样器选择](/nodes/02/KSamplerSelect.md) ★<br/><code>KSamplerSelect</code>                                       | 采样器对象 | 1  | SAMPLER |
| [采样器 AR 视频](/nodes/02/SamplerARVideo.md)<br/><code>SamplerARVideo</code>                                      | 采样器对象 | 1  | SAMPLER |
| [DPMAdaptative采样器](/nodes/02/SamplerDPMAdaptative.md) ★<br/><code>SamplerDPMAdaptative</code>                 | 采样器对象 | 10 | SAMPLER |
| [DPMPP_2M_SDE采样器](/nodes/02/SamplerDPMPP_2M_SDE.md) ★<br/><code>SamplerDPMPP_2M_SDE</code>                    | 采样器对象 | 4  | SAMPLER |
| [DPMPP_2S_Ancestral采样器](/nodes/02/SamplerDPMPP_2S_Ancestral.md)<br/><code>SamplerDPMPP_2S_Ancestral</code>    | 采样器对象 | 2  | SAMPLER |
| [DPMPP_3M_SDE采样器](/nodes/02/SamplerDPMPP_3M_SDE.md) ★<br/><code>SamplerDPMPP_3M_SDE</code>                    | 采样器对象 | 3  | SAMPLER |
| [DPMPP_SDE采样器](/nodes/02/SamplerDPMPP_SDE.md)<br/><code>SamplerDPMPP_SDE</code>                               | 采样器对象 | 4  | SAMPLER |
| [ER_SDE采样器](/nodes/02/SamplerER_SDE.md)<br/><code>SamplerER_SDE</code>                                        | 采样器对象 | 4  | SAMPLER |
| [EulerAncestral采样器](/nodes/02/SamplerEulerAncestral.md) ★<br/><code>SamplerEulerAncestral</code>              | 采样器对象 | 2  | SAMPLER |
| [EulerAncestralCFG++采样器](/nodes/02/SamplerEulerAncestralCFGPP.md)<br/><code>SamplerEulerAncestralCFGPP</code> | 采样器对象 | 2  | SAMPLER |
| [SamplerLCM](/nodes/02/SamplerLCM.md) ★<br/><code>SamplerLCM</code>                                           | 采样器对象 | 3  | SAMPLER |
| [LCM缩放采样器](/nodes/02/SamplerLCMUpscale.md)<br/><code>SamplerLCMUpscale</code>                                 | 采样器对象 | 3  | SAMPLER |
| [LMS采样器](/nodes/02/SamplerLMS.md)<br/><code>SamplerLMS</code>                                                 | 采样器对象 | 1  | SAMPLER |
| [SASolver采样器](/nodes/02/SamplerSASolver.md)<br/><code>SamplerSASolver</code>                                  | 采样器对象 | 9  | SAMPLER |
| [SEEDS2采样器](/nodes/02/SamplerSEEDS2.md)<br/><code>SamplerSEEDS2</code>                                        | 采样器对象 | 4  | SAMPLER |
| [VOIDSampler](/nodes/02/VOIDSampler.md)<br/><code>VOIDSampler</code>                                          | 采样器对象 | 0  | SAMPLER |

### 采样 · 调度器

<span class="catpath">`model/sampling/schedulers` · 14 个</span>

| 节点                                                                                                    | 角色    | 参数 | 输出     |
| ----------------------------------------------------------------------------------------------------- | ----- | -- | ------ |
| [AlignYourSteps调度器](/nodes/02/AlignYourStepsScheduler.md)<br/><code>AlignYourStepsScheduler</code>    | 噪声调度表 | 3  | SIGMAS |
| [基本调度器](/nodes/02/BasicScheduler.md) ★<br/><code>BasicScheduler</code>                                | 噪声调度表 | 4  | SIGMAS |
| [Beta采样调度器](/nodes/02/BetaSamplingScheduler.md)<br/><code>BetaSamplingScheduler</code>                | 噪声调度表 | 4  | SIGMAS |
| [Exponential调度器](/nodes/02/ExponentialScheduler.md)<br/><code>ExponentialScheduler</code>             | 噪声调度表 | 3  | SIGMAS |
| [Flux2调度器](/nodes/02/Flux2Scheduler.md)<br/><code>Flux2Scheduler</code>                               | 噪声调度表 | 3  | SIGMAS |
| [GITS调度器](/nodes/02/GITSScheduler.md)<br/><code>GITSScheduler</code>                                  | 噪声调度表 | 3  | SIGMAS |
| [Ideogram 4 调度器](/nodes/02/Ideogram4Scheduler.md)<br/><code>Ideogram4Scheduler</code>                 | 噪声调度表 | 5  | SIGMAS |
| [Karras调度器](/nodes/02/KarrasScheduler.md) ★<br/><code>KarrasScheduler</code>                          | 噪声调度表 | 4  | SIGMAS |
| [Laplace调度器](/nodes/02/LaplaceScheduler.md)<br/><code>LaplaceScheduler</code>                         | 噪声调度表 | 5  | SIGMAS |
| [LTXV调度器](/nodes/02/LTXVScheduler.md)<br/><code>LTXVScheduler</code>                                  | 噪声调度表 | 6  | SIGMAS |
| [OptimalSteps调度器](/nodes/02/OptimalStepsScheduler.md)<br/><code>OptimalStepsScheduler</code>          | 噪声调度表 | 3  | SIGMAS |
| [Polyexponential调度器](/nodes/02/PolyexponentialScheduler.md)<br/><code>PolyexponentialScheduler</code> | 噪声调度表 | 4  | SIGMAS |
| [SDTurbo调度器](/nodes/02/SDTurboScheduler.md)<br/><code>SDTurboScheduler</code>                         | 噪声调度表 | 3  | SIGMAS |
| [VPS调度器](/nodes/02/VPScheduler.md)<br/><code>VPScheduler</code>                                       | 噪声调度表 | 4  | SIGMAS |

### 采样 · 引导器

<span class="catpath">`model/sampling/guiders` · 8 个</span>

| 节点                                                                                            | 角色   | 参数 | 输出     |
| --------------------------------------------------------------------------------------------- | ---- | -- | ------ |
| [基本引导器](/nodes/02/BasicGuider.md) ★<br/><code>BasicGuider</code>                              | 引导器  | 2  | GUIDER |
| [CFG引导器](/nodes/02/CFGGuider.md) ★<br/><code>CFGGuider</code>                                 | 引导器  | 4  | GUIDER |
| [CFG 覆盖](/nodes/02/CFGOverride.md)<br/><code>CFGOverride</code>                               | 模型补丁 | 4  | MODEL  |
| [双CFG引导器](/nodes/02/DualCFGGuider.md) ★<br/><code>DualCFGGuider</code>                        | 引导器  | 7  | GUIDER |
| [双模型 CFG 指导器](/nodes/02/DualModelGuider.md)<br/><code>DualModelGuider</code>                  | 引导器  | 5  | GUIDER |
| [LTXV 双CFG引导器](/nodes/02/LTXVDualCFGGuider.md)<br/><code>LTXVDualCFGGuider</code>             | 引导器  | 5  | GUIDER |
| [视频线性CFG引导](/nodes/02/VideoLinearCFGGuidance.md)<br/><code>VideoLinearCFGGuidance</code>      | 模型补丁 | 2  | MODEL  |
| [视频三角形CFG引导](/nodes/02/VideoTriangleCFGGuidance.md)<br/><code>VideoTriangleCFGGuidance</code> | 模型补丁 | 2  | MODEL  |

### 采样 · 噪声调度表

<span class="catpath">`model/sampling/sigmas` · 7 个</span>

| 节点                                                                                            | 角色    | 参数 | 输出              |
| --------------------------------------------------------------------------------------------- | ----- | -- | --------------- |
| [插值扩展Sigmas](/nodes/02/ExtendIntermediateSigmas.md)<br/><code>ExtendIntermediateSigmas</code> | 噪声调度表 | 5  | SIGMAS          |
| [翻转Sigma](/nodes/02/FlipSigmas.md) ★<br/><code>FlipSigmas</code>                              | 噪声调度表 | 1  | SIGMAS          |
| [自定义Sigmas](/nodes/02/ManualSigmas.md) ★<br/><code>ManualSigmas</code>                        | 噪声调度表 | 1  | SIGMAS          |
| [采样比到Sigma](/nodes/02/SamplingPercentToSigma.md)<br/><code>SamplingPercentToSigma</code>      | 数值读取  | 3  | FLOAT           |
| [设置第一个Sigma](/nodes/02/SetFirstSigma.md) ★<br/><code>SetFirstSigma</code>                     | 噪声调度表 | 2  | SIGMAS          |
| [分离Sigma](/nodes/02/SplitSigmas.md) ★<br/><code>SplitSigmas</code>                            | 噪声调度表 | 2  | SIGMAS / SIGMAS |
| [分离Sigma降噪](/nodes/02/SplitSigmasDenoise.md) ★<br/><code>SplitSigmasDenoise</code>            | 噪声调度表 | 2  | SIGMAS / SIGMAS |

### 采样 · 自定义流程

<span class="catpath">`model/sampling/custom` · 3 个</span>

| 节点                                                                                        | 角色   | 参数 | 输出              |
| ----------------------------------------------------------------------------------------- | ---- | -- | --------------- |
| [自适应投影引导](/nodes/02/APG.md)<br/><code>APG</code>                                          | 模型补丁 | 4  | MODEL           |
| [自定义采样器](/nodes/02/SamplerCustom.md) ★<br/><code>SamplerCustom</code>                     | 采样器  | 9  | LATENT / LATENT |
| [自定义采样器（高级）](/nodes/02/SamplerCustomAdvanced.md) ★<br/><code>SamplerCustomAdvanced</code> | 采样器  | 5  | LATENT / LATENT |

### 采样 · 噪声源

<span class="catpath">`model/sampling/noise` · 3 个</span>

| 节点                                                                | 角色  | 参数 | 输出     |
| ----------------------------------------------------------------- | --- | -- | ------ |
| [添加噪波](/nodes/02/AddNoise.md) ★<br/><code>AddNoise</code>         | 采样器 | 4  | LATENT |
| [禁用噪波](/nodes/02/DisableNoise.md) ★<br/><code>DisableNoise</code> | 噪声源 | 0  | NOISE  |
| [随机噪波](/nodes/02/RandomNoise.md) ★<br/><code>RandomNoise</code>   | 噪声源 | 1  | NOISE  |

### 采样

<span class="catpath">`model/sampling` · 2 个</span>

| 节点                                                                            | 角色  | 参数 | 输出     |
| ----------------------------------------------------------------------------- | --- | -- | ------ |
| [K采样器](/nodes/02/KSampler.md) ★<br/><code>KSampler</code>                     | 采样器 | 10 | LATENT |
| [K采样器（高级）](/nodes/02/KSamplerAdvanced.md) ★<br/><code>KSamplerAdvanced</code> | 采样器 | 13 | LATENT |

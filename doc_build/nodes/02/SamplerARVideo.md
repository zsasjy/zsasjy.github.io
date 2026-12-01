> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 采样器 AR 视频（SamplerARVideo）

<div class="node-meta"><code>SamplerARVideo</code><span>model/sampling/samplers</span><span>角色：采样器对象</span></div>

Sampler AR Video 节点为自回归视频模型提供了一种专门的采样方法，例如使用 Causal Forcing 或 Self-Forcing 技术的模型。它直接在工作流中管理与自回归（AR）循环相关的所有参数，方便配置模型如何逐步生成视频帧。

## 参数

| 参数                    | 类型  | 默认 / 范围 | 说明                                                                             |
| --------------------- | --- | ------- | ------------------------------------------------------------------------------ |
| `num_frame_per_block` | INT | 1 \~ 64 | 每个自回归块生成的帧数。值为 1 表示模型一次生成一帧（逐帧模式），值为 3 表示一次生成三帧（分块模式）。此设置必须与检查点的训练模式相匹配。默认值：1。 |

## 输出

| 输出      | 类型      | 说明    |
| ------- | ------- | ----- |
| SAMPLER | SAMPLER | 采样器对象 |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SamplerCustom / SamplerCustomAdvanced
- **接线**：输出 SAMPLER 对象，接 SamplerCustom / SamplerCustomAdvanced 的 `sampler` 口，替代 KSampler 的采样器下拉框。

## 使用案例

从 `num_frame_per_block`（1） 开始填就能跑起来。输出通常接 `SamplerCustom`。输出类型是 SAMPLER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SamplerARVideo 端口与连线示意](/svg/SamplerARVideo.svg)

## 同类节点

[K采样器选择](/nodes/02/KSamplerSelect.md) · [DPMAdaptative采样器](/nodes/02/SamplerDPMAdaptative.md) · [DPMPP_2M_SDE采样器](/nodes/02/SamplerDPMPP_2M_SDE.md) · [DPMPP_3M_SDE采样器](/nodes/02/SamplerDPMPP_3M_SDE.md) · [EulerAncestral采样器](/nodes/02/SamplerEulerAncestral.md) · [SamplerLCM](/nodes/02/SamplerLCM.md) · [DPMPP_2S_Ancestral采样器](/nodes/02/SamplerDPMPP_2S_Ancestral.md) · [DPMPP_SDE采样器](/nodes/02/SamplerDPMPP_SDE.md) · [ER_SDE采样器](/nodes/02/SamplerER_SDE.md) · [EulerAncestralCFG++采样器](/nodes/02/SamplerEulerAncestralCFGPP.md) · [LCM缩放采样器](/nodes/02/SamplerLCMUpscale.md) · [LMS采样器](/nodes/02/SamplerLMS.md)

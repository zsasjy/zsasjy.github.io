> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# K采样器选择（KSamplerSelect）

<div class="node-meta"><code>KSamplerSelect</code><span>model/sampling/samplers</span><span>角色：采样器对象</span><span class="star">★ 常用节点</span></div>

KSamplerSelect 节点旨在根据提供的采样器名称选择特定的采样器。它抽象了采样器选择的复杂性，使用户能够轻松地在不同采样策略之间切换以完成任务。

## 参数

| 参数             | 类型    | 默认 / 范围                                                           | 说明                                                        |
| -------------- | ----- | ----------------------------------------------------------------- | --------------------------------------------------------- |
| `sampler_name` | COMBO | euler、euler_cfg_pp、euler_ancestral、euler_ancestral_cfg_pp …共 41 项 | 决定去噪算法。dpmpp_2m / euler_ancestral 最常用；dpmpp_3m_sde 细节多但慢。 |

## 输出

| 输出      | 类型      | 说明    |
| ------- | ------- | ----- |
| SAMPLER | SAMPLER | 采样器对象 |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SamplerCustom / SamplerCustomAdvanced
- **接线**：输出 SAMPLER 对象，接 SamplerCustom / SamplerCustomAdvanced 的 `sampler` 口，替代 KSampler 的采样器下拉框。

## 使用案例

从 `sampler_name`（euler、euler_cfg_pp、euler_ancestral、euler_ancestral_cfg_pp …共 41 项） 开始填就能跑起来。输出通常接 `SamplerCustom`。输出类型是 SAMPLER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![KSamplerSelect 端口与连线示意](/svg/KSamplerSelect.svg)

## 同类节点

[DPMAdaptative采样器](/nodes/02/SamplerDPMAdaptative.md) · [DPMPP_2M_SDE采样器](/nodes/02/SamplerDPMPP_2M_SDE.md) · [DPMPP_3M_SDE采样器](/nodes/02/SamplerDPMPP_3M_SDE.md) · [EulerAncestral采样器](/nodes/02/SamplerEulerAncestral.md) · [SamplerLCM](/nodes/02/SamplerLCM.md) · [采样器 AR 视频](/nodes/02/SamplerARVideo.md) · [DPMPP_2S_Ancestral采样器](/nodes/02/SamplerDPMPP_2S_Ancestral.md) · [DPMPP_SDE采样器](/nodes/02/SamplerDPMPP_SDE.md) · [ER_SDE采样器](/nodes/02/SamplerER_SDE.md) · [EulerAncestralCFG++采样器](/nodes/02/SamplerEulerAncestralCFGPP.md) · [LCM缩放采样器](/nodes/02/SamplerLCMUpscale.md) · [LMS采样器](/nodes/02/SamplerLMS.md)

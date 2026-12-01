> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# EulerAncestral采样器（SamplerEulerAncestral）

<div class="node-meta"><code>SamplerEulerAncestral</code><span>model/sampling/samplers</span><span>角色：采样器对象</span><span class="star">★ 常用节点</span></div>

SamplerEulerAncestral 节点会创建一个可在图像生成过程中使用的 Euler Ancestral 采样器。该采样器将 Euler 积分与祖先采样（ancestral sampling）相结合，在每一步中加入一定程度的随机性，从而产生多样化的结果。该节点允许你通过其设置调整所施加随机性的程度。

## 参数

| 参数        | 类型    | 默认 / 范围              | 说明                               |
| --------- | ----- | -------------------- | -------------------------------- |
| `eta`     | FLOAT | 0.0 \~ 100.0，步长 0.01 | 控制采样过程的步长和随机性（默认值：1.0）。这是一个高级参数。 |
| `s_noise` | FLOAT | 0.0 \~ 100.0，步长 0.01 | —                                |

## 输出

| 输出      | 类型      | 说明    |
| ------- | ------- | ----- |
| SAMPLER | SAMPLER | 采样器对象 |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SamplerCustom / SamplerCustomAdvanced
- **接线**：输出 SAMPLER 对象，接 SamplerCustom / SamplerCustomAdvanced 的 `sampler` 口，替代 KSampler 的采样器下拉框。

## 使用案例

从 `eta`（1.0）、`s_noise`（1.0） 开始填就能跑起来。输出通常接 `SamplerCustom`。输出类型是 SAMPLER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SamplerEulerAncestral 端口与连线示意](/svg/SamplerEulerAncestral.svg)

## 同类节点

[K采样器选择](/nodes/02/KSamplerSelect.md) · [DPMAdaptative采样器](/nodes/02/SamplerDPMAdaptative.md) · [DPMPP_2M_SDE采样器](/nodes/02/SamplerDPMPP_2M_SDE.md) · [DPMPP_3M_SDE采样器](/nodes/02/SamplerDPMPP_3M_SDE.md) · [SamplerLCM](/nodes/02/SamplerLCM.md) · [采样器 AR 视频](/nodes/02/SamplerARVideo.md) · [DPMPP_2S_Ancestral采样器](/nodes/02/SamplerDPMPP_2S_Ancestral.md) · [DPMPP_SDE采样器](/nodes/02/SamplerDPMPP_SDE.md) · [ER_SDE采样器](/nodes/02/SamplerER_SDE.md) · [EulerAncestralCFG++采样器](/nodes/02/SamplerEulerAncestralCFGPP.md) · [LCM缩放采样器](/nodes/02/SamplerLCMUpscale.md) · [LMS采样器](/nodes/02/SamplerLMS.md)

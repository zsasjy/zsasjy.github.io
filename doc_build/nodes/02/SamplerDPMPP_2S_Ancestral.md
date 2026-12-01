> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# DPMPP_2S_Ancestral采样器（SamplerDPMPP_2S_Ancestral）

<div class="node-meta"><code>SamplerDPMPP_2S_Ancestral</code><span>model/sampling/samplers</span><span>角色：采样器对象</span></div>

SamplerDPMPP_2S_Ancestral 节点创建一个使用 DPM++ 2S Ancestral 采样方法生成图像的采样器。该采样器结合了确定性和随机性元素，以生成多样化结果，同时保持一定的一致性。它允许您在采样过程中控制随机性和噪声水平。

## 参数

| 参数        | 类型    | 默认 / 范围              | 说明                       |
| --------- | ----- | -------------------- | ------------------------ |
| `eta`     | FLOAT | 0.0 \~ 100.0，步长 0.01 | 控制采样过程中添加的随机噪声量（默认值：1.0） |
| `s_noise` | FLOAT | 0.0 \~ 100.0，步长 0.01 | 控制采样过程中应用的噪声比例（默认值：1.0）  |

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

![SamplerDPMPP_2S_Ancestral 端口与连线示意](/svg/SamplerDPMPP_2S_Ancestral.svg)

## 同类节点

[K采样器选择](/nodes/02/KSamplerSelect.md) · [DPMAdaptative采样器](/nodes/02/SamplerDPMAdaptative.md) · [DPMPP_2M_SDE采样器](/nodes/02/SamplerDPMPP_2M_SDE.md) · [DPMPP_3M_SDE采样器](/nodes/02/SamplerDPMPP_3M_SDE.md) · [EulerAncestral采样器](/nodes/02/SamplerEulerAncestral.md) · [SamplerLCM](/nodes/02/SamplerLCM.md) · [采样器 AR 视频](/nodes/02/SamplerARVideo.md) · [DPMPP_SDE采样器](/nodes/02/SamplerDPMPP_SDE.md) · [ER_SDE采样器](/nodes/02/SamplerER_SDE.md) · [EulerAncestralCFG++采样器](/nodes/02/SamplerEulerAncestralCFGPP.md) · [LCM缩放采样器](/nodes/02/SamplerLCMUpscale.md) · [LMS采样器](/nodes/02/SamplerLMS.md)

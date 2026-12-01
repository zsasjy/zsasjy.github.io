---
title: "DPMPP_3M_SDE采样器（SamplerDPMPP_3M_SDE）"
description: "把某种采样算法封装成可连接的 SAMPLER 对象，是自定义采样流程的算法来源。"
sidebar: false
---

<div class="node-meta"><code>SamplerDPMPP_3M_SDE</code><span>model/sampling/samplers</span><span>角色：采样器对象</span><span class="star">★ 常用节点</span></div>

SamplerDPMPP_3M_SDE 节点用于创建 DPM++ 3M SDE 采样器，供采样过程使用。该采样器采用三阶多步随机微分方程方法，并支持可配置的噪声参数。此节点允许你选择在 GPU 或 CPU 上执行噪声计算。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `eta` | FLOAT | 0.0 ~ 100.0，步长 0.01 | 控制采样过程的随机性（默认值：1.0） |
| `s_noise` | FLOAT | 0.0 ~ 100.0，步长 0.01 | 控制采样过程中添加的噪声量（默认值：1.0） |
| `noise_device` | COMBO | gpu、cpu | 需接入 RandomNoise / DisableNoise 等噪声节点，自定义采样流程必填。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| SAMPLER | SAMPLER | 采样器对象 |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SamplerCustom / SamplerCustomAdvanced
- **接线**：输出 SAMPLER 对象，接 SamplerCustom / SamplerCustomAdvanced 的 `sampler` 口，替代 KSampler 的采样器下拉框。

## 使用案例

从 `eta`（1.0）、`s_noise`（1.0）、`noise_device`（gpu、cpu） 开始填就能跑起来。输出通常接 `SamplerCustom`。输出类型是 SAMPLER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SamplerDPMPP_3M_SDE 端口与连线示意](/svg/SamplerDPMPP_3M_SDE.svg)

## 同类节点

[K采样器选择](/nodes/02/KSamplerSelect) · [DPMAdaptative采样器](/nodes/02/SamplerDPMAdaptative) · [DPMPP_2M_SDE采样器](/nodes/02/SamplerDPMPP_2M_SDE) · [EulerAncestral采样器](/nodes/02/SamplerEulerAncestral) · [SamplerLCM](/nodes/02/SamplerLCM) · [采样器 AR 视频](/nodes/02/SamplerARVideo) · [DPMPP_2S_Ancestral采样器](/nodes/02/SamplerDPMPP_2S_Ancestral) · [DPMPP_SDE采样器](/nodes/02/SamplerDPMPP_SDE) · [ER_SDE采样器](/nodes/02/SamplerER_SDE) · [EulerAncestralCFG++采样器](/nodes/02/SamplerEulerAncestralCFGPP) · [LCM缩放采样器](/nodes/02/SamplerLCMUpscale) · [LMS采样器](/nodes/02/SamplerLMS)


---
title: "LMS采样器（SamplerLMS）"
description: "把某种采样算法封装成可连接的 SAMPLER 对象，是自定义采样流程的算法来源。"
sidebar: false
---

<div class="node-meta"><code>SamplerLMS</code><span>model/sampling/samplers</span><span>角色：采样器对象</span></div>

SamplerLMS 节点创建用于扩散模型的最小均方（LMS）采样器。它会生成一个采样器对象，可在采样过程中使用，以便你控制 LMS 算法的阶数，从而实现数值稳定性与准确性。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `order` | INT | 1 ~ 100 | — |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| SAMPLER | SAMPLER | 采样器对象 |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SamplerCustom / SamplerCustomAdvanced
- **接线**：输出 SAMPLER 对象，接 SamplerCustom / SamplerCustomAdvanced 的 `sampler` 口，替代 KSampler 的采样器下拉框。

## 使用案例

从 `order`（4） 开始填就能跑起来。输出通常接 `SamplerCustom`。输出类型是 SAMPLER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SamplerLMS 端口与连线示意](/svg/SamplerLMS.svg)

## 同类节点

[K采样器选择](/nodes/02/KSamplerSelect) · [DPMAdaptative采样器](/nodes/02/SamplerDPMAdaptative) · [DPMPP_2M_SDE采样器](/nodes/02/SamplerDPMPP_2M_SDE) · [DPMPP_3M_SDE采样器](/nodes/02/SamplerDPMPP_3M_SDE) · [EulerAncestral采样器](/nodes/02/SamplerEulerAncestral) · [SamplerLCM](/nodes/02/SamplerLCM) · [采样器 AR 视频](/nodes/02/SamplerARVideo) · [DPMPP_2S_Ancestral采样器](/nodes/02/SamplerDPMPP_2S_Ancestral) · [DPMPP_SDE采样器](/nodes/02/SamplerDPMPP_SDE) · [ER_SDE采样器](/nodes/02/SamplerER_SDE) · [EulerAncestralCFG++采样器](/nodes/02/SamplerEulerAncestralCFGPP) · [LCM缩放采样器](/nodes/02/SamplerLCMUpscale)


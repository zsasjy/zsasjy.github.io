> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SEEDS2采样器（SamplerSEEDS2）

<div class="node-meta"><code>SamplerSEEDS2</code><span>model/sampling/samplers</span><span>角色：采样器对象</span></div>

此节点提供用于图像生成的可配置采样器。它基于随机微分方程（SDE）求解器，并可根据其设置表现为多个特定采样器，包括 `seeds_2`、`exp_heun_2_x0` 和 `exp_heun_2_x0_sde`。

## 参数

| 参数            | 类型    | 默认 / 范围              | 说明                        |
| ------------- | ----- | -------------------- | ------------------------- |
| `solver_type` | COMBO | phi_1、phi_2          | —                         |
| `eta`         | FLOAT | 0.0 \~ 100.0，步长 0.01 | 随机强度（默认：1.0）。             |
| `s_noise`     | FLOAT | 0.0 \~ 100.0，步长 0.01 | SDE 噪声乘数（默认：1.0）。         |
| `r`           | FLOAT | 0.01 \~ 1.0，步长 0.01  | 中间阶段（c2 节点）的相对步长（默认：0.5）。 |

## 输出

| 输出      | 类型      | 说明    |
| ------- | ------- | ----- |
| SAMPLER | SAMPLER | 采样器对象 |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SamplerCustom / SamplerCustomAdvanced
- **接线**：输出 SAMPLER 对象，接 SamplerCustom / SamplerCustomAdvanced 的 `sampler` 口，替代 KSampler 的采样器下拉框。

## 使用案例

从 `solver_type`（phi_1、phi_2）、`eta`（1.0）、`s_noise`（1.0） 开始填就能跑起来。输出通常接 `SamplerCustom`。输出类型是 SAMPLER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SamplerSEEDS2 端口与连线示意](/svg/SamplerSEEDS2.svg)

## 同类节点

[K采样器选择](/nodes/02/KSamplerSelect.md) · [DPMAdaptative采样器](/nodes/02/SamplerDPMAdaptative.md) · [DPMPP_2M_SDE采样器](/nodes/02/SamplerDPMPP_2M_SDE.md) · [DPMPP_3M_SDE采样器](/nodes/02/SamplerDPMPP_3M_SDE.md) · [EulerAncestral采样器](/nodes/02/SamplerEulerAncestral.md) · [SamplerLCM](/nodes/02/SamplerLCM.md) · [采样器 AR 视频](/nodes/02/SamplerARVideo.md) · [DPMPP_2S_Ancestral采样器](/nodes/02/SamplerDPMPP_2S_Ancestral.md) · [DPMPP_SDE采样器](/nodes/02/SamplerDPMPP_SDE.md) · [ER_SDE采样器](/nodes/02/SamplerER_SDE.md) · [EulerAncestralCFG++采样器](/nodes/02/SamplerEulerAncestralCFGPP.md) · [LCM缩放采样器](/nodes/02/SamplerLCMUpscale.md)

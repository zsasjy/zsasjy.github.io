> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# DPMAdaptative采样器（SamplerDPMAdaptative）

<div class="node-meta"><code>SamplerDPMAdaptative</code><span>model/sampling/samplers</span><span>角色：采样器对象</span><span class="star">★ 常用节点</span></div>

SamplerDPMAdaptative 节点实现了一个自适应 DPM（扩散概率模型）采样器，可在采样过程中自动调整步长。它使用基于容差的误差控制来确定最优步长，在计算效率与采样精度之间取得平衡。这种自适应方法有助于在保持质量的同时，潜在地减少所需的步数。

## 参数

| 参数              | 类型    | 默认 / 范围              | 说明                    |
| --------------- | ----- | -------------------- | --------------------- |
| `order`         | INT   | 2 \~ 3               | 采样器方法的阶数（默认值：3）       |
| `rtol`          | FLOAT | 0.0 \~ 100.0，步长 0.01 | 误差控制的相对容差（默认值：0.05）   |
| `atol`          | FLOAT | 0.0 \~ 100.0，步长 0.01 | 误差控制的绝对容差（默认值：0.0078） |
| `h_init`        | FLOAT | 0.0 \~ 100.0，步长 0.01 | 初始步长（默认值：0.05）        |
| `pcoeff`        | FLOAT | 0.0 \~ 100.0，步长 0.01 | 步长控制的比例系数（默认值：0.0）    |
| `icoeff`        | FLOAT | 0.0 \~ 100.0，步长 0.01 | 步长控制的积分系数（默认值：1.0）    |
| `dcoeff`        | FLOAT | 0.0 \~ 100.0，步长 0.01 | 步长控制的微分系数（默认值：0.0）    |
| `accept_safety` | FLOAT | 0.0 \~ 100.0，步长 0.01 | 步长接受的安全系数（默认值：0.81）   |
| `eta`           | FLOAT | 0.0 \~ 100.0，步长 0.01 | 随机性参数（默认值：0.0）        |
| `s_noise`       | FLOAT | 0.0 \~ 100.0，步长 0.01 | 噪声缩放因子（默认值：1.0）       |

## 输出

| 输出      | 类型      | 说明    |
| ------- | ------- | ----- |
| SAMPLER | SAMPLER | 采样器对象 |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SamplerCustom / SamplerCustomAdvanced
- **接线**：输出 SAMPLER 对象，接 SamplerCustom / SamplerCustomAdvanced 的 `sampler` 口，替代 KSampler 的采样器下拉框。

## 使用案例

从 `order`（3）、`rtol`（0.05）、`atol`（0.0078） 开始填就能跑起来。输出通常接 `SamplerCustom`。输出类型是 SAMPLER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SamplerDPMAdaptative 端口与连线示意](/svg/SamplerDPMAdaptative.svg)

## 同类节点

[K采样器选择](/nodes/02/KSamplerSelect.md) · [DPMPP_2M_SDE采样器](/nodes/02/SamplerDPMPP_2M_SDE.md) · [DPMPP_3M_SDE采样器](/nodes/02/SamplerDPMPP_3M_SDE.md) · [EulerAncestral采样器](/nodes/02/SamplerEulerAncestral.md) · [SamplerLCM](/nodes/02/SamplerLCM.md) · [采样器 AR 视频](/nodes/02/SamplerARVideo.md) · [DPMPP_2S_Ancestral采样器](/nodes/02/SamplerDPMPP_2S_Ancestral.md) · [DPMPP_SDE采样器](/nodes/02/SamplerDPMPP_SDE.md) · [ER_SDE采样器](/nodes/02/SamplerER_SDE.md) · [EulerAncestralCFG++采样器](/nodes/02/SamplerEulerAncestralCFGPP.md) · [LCM缩放采样器](/nodes/02/SamplerLCMUpscale.md) · [LMS采样器](/nodes/02/SamplerLMS.md)

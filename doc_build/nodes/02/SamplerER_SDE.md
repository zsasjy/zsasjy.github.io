> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# ER_SDE采样器（SamplerER_SDE）

<div class="node-meta"><code>SamplerER_SDE</code><span>model/sampling/samplers</span><span>角色：采样器对象</span></div>

SamplerER_SDE 节点为扩散模型提供专门的采样方法，支持不同的求解器类型：ER-SDE、Reverse-time SDE 和 ODE。它允许你控制采样过程的随机行为以及计算阶段的数量。该节点会根据所选的求解器类型自动调整设置，以确保采样器正常工作。

## 参数

| 参数            | 类型    | 默认 / 范围                     | 说明                                                                                    |
| ------------- | ----- | --------------------------- | ------------------------------------------------------------------------------------- |
| `solver_type` | COMBO | ER-SDE、Reverse-time SDE、ODE | —                                                                                     |
| `max_stage`   | INT   | 1 \~ 3                      | 随机/限制范围上界。                                                                            |
| `eta`         | FLOAT | 0.0 \~ 10.0，步长 0.01         | SDE 的随机强度。<br>当 eta=0 时，它们退化为确定性 ODE。<br>较大的 eta 值可能导致无效输出。如果出现这种情况，请尝试减小该值。（默认值：1.0） |
| `s_noise`     | FLOAT | 0.0 \~ 100.0，步长 0.01        | 采样过程的噪声缩放因子（默认值：1.0）。控制采样期间应用的噪声量。                                                    |

## 输出

| 输出      | 类型      | 说明    |
| ------- | ------- | ----- |
| SAMPLER | SAMPLER | 采样器对象 |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SamplerCustom / SamplerCustomAdvanced
- **接线**：输出 SAMPLER 对象，接 SamplerCustom / SamplerCustomAdvanced 的 `sampler` 口，替代 KSampler 的采样器下拉框。

## 使用案例

从 `solver_type`（ER-SDE、Reverse-time SDE、ODE）、`max_stage`（3）、`eta`（1.0） 开始填就能跑起来。输出通常接 `SamplerCustom`。输出类型是 SAMPLER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SamplerER_SDE 端口与连线示意](/svg/SamplerER_SDE.svg)

## 同类节点

[K采样器选择](/nodes/02/KSamplerSelect.md) · [DPMAdaptative采样器](/nodes/02/SamplerDPMAdaptative.md) · [DPMPP_2M_SDE采样器](/nodes/02/SamplerDPMPP_2M_SDE.md) · [DPMPP_3M_SDE采样器](/nodes/02/SamplerDPMPP_3M_SDE.md) · [EulerAncestral采样器](/nodes/02/SamplerEulerAncestral.md) · [SamplerLCM](/nodes/02/SamplerLCM.md) · [采样器 AR 视频](/nodes/02/SamplerARVideo.md) · [DPMPP_2S_Ancestral采样器](/nodes/02/SamplerDPMPP_2S_Ancestral.md) · [DPMPP_SDE采样器](/nodes/02/SamplerDPMPP_SDE.md) · [EulerAncestralCFG++采样器](/nodes/02/SamplerEulerAncestralCFGPP.md) · [LCM缩放采样器](/nodes/02/SamplerLCMUpscale.md) · [LMS采样器](/nodes/02/SamplerLMS.md)

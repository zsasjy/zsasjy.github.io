> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SamplerLCM（SamplerLCM）

<div class="node-meta"><code>SamplerLCM</code><span>model/sampling/samplers</span><span>角色：采样器对象</span><span class="star">★ 常用节点</span></div>

此节点提供带有可调节每步噪声的 LCM（Latent Consistency Model）采样器。它允许你控制采样期间施加的噪声量：`s_noise` 充当模型训练噪声尺度的乘数，噪声水平可以从第一步到最后一步变化。随后，可以将配置好的采样器接入采样工作流。

## 参数

| 参数               | 类型    | 默认 / 范围             | 说明                                               |
| ---------------- | ----- | ------------------- | ------------------------------------------------ |
| `s_noise`        | FLOAT | 0.0 \~ 64.0，步长 0.01 | 第一步的每步噪声乘数（1.0 = 匹配训练）。默认值：1.0。                  |
| `s_noise_end`    | FLOAT | 0.0 \~ 64.0，步长 0.01 | 最后一步的每步噪声乘数。将其设置为与 `s_noise` 相等，以获得恒定调度。默认值：1.0。 |
| `noise_clip_std` | FLOAT | 0.0 \~ 10.0，步长 0.01 | 将每步噪声钳制到 +/- N\*std。0 表示禁用。默认值：0.0。              |

## 输出

| 输出      | 类型      | 说明    |
| ------- | ------- | ----- |
| SAMPLER | SAMPLER | 采样器对象 |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SamplerCustom / SamplerCustomAdvanced
- **接线**：输出 SAMPLER 对象，接 SamplerCustom / SamplerCustomAdvanced 的 `sampler` 口，替代 KSampler 的采样器下拉框。

## 使用案例

从 `s_noise`（1.0）、`s_noise_end`（1.0）、`noise_clip_std`（0.0） 开始填就能跑起来。输出通常接 `SamplerCustom`。输出类型是 SAMPLER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SamplerLCM 端口与连线示意](/svg/SamplerLCM.svg)

## 同类节点

[K采样器选择](/nodes/02/KSamplerSelect.md) · [DPMAdaptative采样器](/nodes/02/SamplerDPMAdaptative.md) · [DPMPP_2M_SDE采样器](/nodes/02/SamplerDPMPP_2M_SDE.md) · [DPMPP_3M_SDE采样器](/nodes/02/SamplerDPMPP_3M_SDE.md) · [EulerAncestral采样器](/nodes/02/SamplerEulerAncestral.md) · [采样器 AR 视频](/nodes/02/SamplerARVideo.md) · [DPMPP_2S_Ancestral采样器](/nodes/02/SamplerDPMPP_2S_Ancestral.md) · [DPMPP_SDE采样器](/nodes/02/SamplerDPMPP_SDE.md) · [ER_SDE采样器](/nodes/02/SamplerER_SDE.md) · [EulerAncestralCFG++采样器](/nodes/02/SamplerEulerAncestralCFGPP.md) · [LCM缩放采样器](/nodes/02/SamplerLCMUpscale.md) · [LMS采样器](/nodes/02/SamplerLMS.md)

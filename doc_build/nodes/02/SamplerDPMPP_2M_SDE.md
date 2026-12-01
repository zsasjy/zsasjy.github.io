> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# DPMPP_2M_SDE采样器（SamplerDPMPP_2M_SDE）

<div class="node-meta"><code>SamplerDPMPP_2M_SDE</code><span>model/sampling/samplers</span><span>角色：采样器对象</span><span class="star">★ 常用节点</span></div>

SamplerDPMPP_2M_SDE 节点为扩散模型创建一个 DPM++ 2M SDE 采样器。该采样器使用二阶微分方程求解器结合随机微分方程来生成样本。它提供了不同的求解器类型和噪声处理选项来控制采样过程。

## 参数

| 参数             | 类型    | 默认 / 范围              | 说明                                              |
| -------------- | ----- | -------------------- | ----------------------------------------------- |
| `solver_type`  | COMBO | midpoint、heun        | —                                               |
| `eta`          | FLOAT | 0.0 \~ 100.0，步长 0.01 | 控制采样过程的随机性（默认值：1.0）                             |
| `s_noise`      | FLOAT | 0.0 \~ 100.0，步长 0.01 | 控制采样过程中添加的噪声量（默认值：1.0）                          |
| `noise_device` | COMBO | gpu、cpu              | 需接入 RandomNoise / DisableNoise 等噪声节点，自定义采样流程必填。 |

## 输出

| 输出      | 类型      | 说明    |
| ------- | ------- | ----- |
| SAMPLER | SAMPLER | 采样器对象 |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SamplerCustom / SamplerCustomAdvanced
- **接线**：输出 SAMPLER 对象，接 SamplerCustom / SamplerCustomAdvanced 的 `sampler` 口，替代 KSampler 的采样器下拉框。

## 使用案例

从 `solver_type`（midpoint、heun）、`eta`（1.0）、`s_noise`（1.0） 开始填就能跑起来。输出通常接 `SamplerCustom`。输出类型是 SAMPLER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SamplerDPMPP_2M_SDE 端口与连线示意](/svg/SamplerDPMPP_2M_SDE.svg)

## 同类节点

[K采样器选择](/nodes/02/KSamplerSelect.md) · [DPMAdaptative采样器](/nodes/02/SamplerDPMAdaptative.md) · [DPMPP_3M_SDE采样器](/nodes/02/SamplerDPMPP_3M_SDE.md) · [EulerAncestral采样器](/nodes/02/SamplerEulerAncestral.md) · [SamplerLCM](/nodes/02/SamplerLCM.md) · [采样器 AR 视频](/nodes/02/SamplerARVideo.md) · [DPMPP_2S_Ancestral采样器](/nodes/02/SamplerDPMPP_2S_Ancestral.md) · [DPMPP_SDE采样器](/nodes/02/SamplerDPMPP_SDE.md) · [ER_SDE采样器](/nodes/02/SamplerER_SDE.md) · [EulerAncestralCFG++采样器](/nodes/02/SamplerEulerAncestralCFGPP.md) · [LCM缩放采样器](/nodes/02/SamplerLCMUpscale.md) · [LMS采样器](/nodes/02/SamplerLMS.md)

> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LCM缩放采样器（SamplerLCMUpscale）

<div class="node-meta"><code>SamplerLCMUpscale</code><span>model/sampling/samplers</span><span>角色：采样器对象</span></div>

此节点提供一种专用采样方法，将潜在一致性模型（LCM）采样与渐进式图像放大相结合。在采样过程中，图像会使用选定的插值方法逐步放大至目标缩放比例，从而在单次采样中实现更高分辨率的结果。该节点输出一个已配置的采样器对象，可连接到采样节点使用。

## 参数

| 参数               | 类型    | 默认 / 范围                                    | 说明                                       |
| ---------------- | ----- | ------------------------------------------ | ---------------------------------------- |
| `scale_ratio`    | FLOAT | 0.1 \~ 20.0，步长 0.01                        | 整体缩放比例。                                  |
| `scale_steps`    | INT   | -1 \~ 1000                                 | 整体缩放比例。                                  |
| `upscale_method` | COMBO | bislerp、nearest-exact、bilinear、area …共 5 项 | nearest-exact 最快、lanczos 最锐、bicubic 最均衡。 |

## 输出

| 输出      | 类型      | 说明    |
| ------- | ------- | ----- |
| SAMPLER | SAMPLER | 采样器对象 |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SamplerCustom / SamplerCustomAdvanced
- **接线**：输出 SAMPLER 对象，接 SamplerCustom / SamplerCustomAdvanced 的 `sampler` 口，替代 KSampler 的采样器下拉框。

## 使用案例

从 `scale_ratio`（1.0）、`scale_steps`（-1）、`upscale_method`（bislerp、nearest-exact、bilinear、area …共 5 项） 开始填就能跑起来。输出通常接 `SamplerCustom`。输出类型是 SAMPLER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SamplerLCMUpscale 端口与连线示意](/svg/SamplerLCMUpscale.svg)

## 同类节点

[K采样器选择](/nodes/02/KSamplerSelect.md) · [DPMAdaptative采样器](/nodes/02/SamplerDPMAdaptative.md) · [DPMPP_2M_SDE采样器](/nodes/02/SamplerDPMPP_2M_SDE.md) · [DPMPP_3M_SDE采样器](/nodes/02/SamplerDPMPP_3M_SDE.md) · [EulerAncestral采样器](/nodes/02/SamplerEulerAncestral.md) · [SamplerLCM](/nodes/02/SamplerLCM.md) · [采样器 AR 视频](/nodes/02/SamplerARVideo.md) · [DPMPP_2S_Ancestral采样器](/nodes/02/SamplerDPMPP_2S_Ancestral.md) · [DPMPP_SDE采样器](/nodes/02/SamplerDPMPP_SDE.md) · [ER_SDE采样器](/nodes/02/SamplerER_SDE.md) · [EulerAncestralCFG++采样器](/nodes/02/SamplerEulerAncestralCFGPP.md) · [LMS采样器](/nodes/02/SamplerLMS.md)

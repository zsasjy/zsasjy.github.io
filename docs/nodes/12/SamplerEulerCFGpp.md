---
title: "EuleCFG++采样器（SamplerEulerCFGpp）"
description: "把某种采样算法封装成可连接的 SAMPLER 对象，是自定义采样流程的算法来源。"
sidebar: false
---

<div class="node-meta"><code>SamplerEulerCFGpp</code><span>experimental</span><span>角色：采样器对象</span></div>

SamplerEulerCFGpp 节点提供了一种用于生成输出的 Euler CFG++ 采样方法。该节点提供了两种不同版本的 Euler CFG++ 采样器实现，可根据用户偏好进行选择。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `version` | COMBO | regular、alternative | — |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| SAMPLER | SAMPLER | 采样器对象 |

## 怎么接

- **上游**：—（仅参数）
- **下游**：SamplerCustom / SamplerCustomAdvanced
- **接线**：输出 SAMPLER 对象，接 SamplerCustom / SamplerCustomAdvanced 的 `sampler` 口，替代 KSampler 的采样器下拉框。

## 使用案例

从 `version`（regular、alternative） 开始填就能跑起来。输出通常接 `SamplerCustom`。输出类型是 SAMPLER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SamplerEulerCFGpp 端口与连线示意](/svg/SamplerEulerCFGpp.svg)

## 同类节点

[差异扩散DifferentialDiffusion](/nodes/12/DifferentialDiffusion) · [保存LoRA](/nodes/12/LoraSave) · [SAG自注意力引导](/nodes/12/SelfAttentionGuidance) · [Torch编译模型](/nodes/12/TorchCompileModel) · [Flux KV 缓存](/nodes/12/FluxKVCache) · [FreSca](/nodes/12/FreSca) · [混合Latent](/nodes/12/LatentBlend) · [真寻太可爱了，她应该有个更好的引导功能！！(。・ω・。)](/nodes/12/Mahiro) · [Perp-Neg（已弃用，使用PerpNegGuider）](/nodes/12/PerpNeg) · [PerpNeg引导器](/nodes/12/PerpNegGuider)


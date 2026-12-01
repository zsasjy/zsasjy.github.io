> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 混合Latent（LatentBlend）

<div class="node-meta"><code>LatentBlend</code><span>experimental</span><span>角色：潜空间处理</span></div>

LatentBlend 节点通过使用指定的混合因子将两个潜在样本混合在一起。它接收两个潜在输入，并创建一个新的输出，其中第一个样本按混合因子加权，第二个样本按逆因子加权。如果输入样本具有不同的形状，第二个样本会自动调整大小以匹配第一个样本的尺寸。

## 参数

| 参数             | 类型           | 默认 / 范围        | 说明               |
| -------------- | ------------ | -------------- | ---------------- |
| `samples1`     | LATENT · 潜空间 | —（连线输入）        | 第一路 latent。      |
| `samples2`     | LATENT · 潜空间 | —（连线输入）        | 第二路 latent。      |
| `blend_factor` | FLOAT        | 0 \~ 1，步长 0.01 | 0 = 全 A，1 = 全 B。 |

## 输出

| 输出  | 类型     | 说明  |
| --- | ------ | --- |
| 潜空间 | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples1`、`samples2`、`blend_factor`（0.5） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LatentBlend 端口与连线示意](/svg/LatentBlend.svg)

## 同类节点

[差异扩散DifferentialDiffusion](/nodes/12/DifferentialDiffusion.md) · [保存LoRA](/nodes/12/LoraSave.md) · [SAG自注意力引导](/nodes/12/SelfAttentionGuidance.md) · [Torch编译模型](/nodes/12/TorchCompileModel.md) · [Flux KV 缓存](/nodes/12/FluxKVCache.md) · [FreSca](/nodes/12/FreSca.md) · [真寻太可爱了，她应该有个更好的引导功能！！(。・ω・。)](/nodes/12/Mahiro.md) · [Perp-Neg（已弃用，使用PerpNegGuider）](/nodes/12/PerpNeg.md) · [PerpNeg引导器](/nodes/12/PerpNegGuider.md) · [EuleCFG++采样器](/nodes/12/SamplerEulerCFGpp.md)

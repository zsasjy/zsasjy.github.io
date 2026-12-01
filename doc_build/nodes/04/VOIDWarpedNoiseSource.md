> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# VOIDWarpedNoiseSource（VOIDWarpedNoiseSource）

<div class="node-meta"><code>VOIDWarpedNoiseSource</code><span>model/latent/void</span><span>角色：噪声源</span></div>

此节点将 LATENT（例如来自 VOIDWarpedNoise 节点的输出）转换为 NOISE 源。这使您能够将预先计算好的扭曲噪声输入到期望噪声源的节点中，例如 SamplerCustomAdvanced。

## 参数

| 参数             | 类型           | 默认 / 范围 | 说明                              |
| -------------- | ------------ | ------- | ------------------------------- |
| `warped_noise` | LATENT · 潜空间 | —（连线输入） | 来自 VOIDWarpedNoise 的扭曲噪声 latent |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| NOISE | NOISE | 噪声 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：SamplerCustomAdvanced / AddNoise
- **接线**：输出 NOISE 给 SamplerCustomAdvanced 的 `noise`；要复现结果就用固定种子的 RandomNoise。

## 使用案例

属于「噪声源」类节点，向下游提供噪声对象。从 `warped_noise` 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `SamplerCustomAdvanced`。输出类型是 NOISE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![VOIDWarpedNoiseSource 端口与连线示意](/svg/VOIDWarpedNoiseSource.svg)

## 同类节点

[VOIDWarpedNoise](/nodes/04/VOIDWarpedNoise.md)

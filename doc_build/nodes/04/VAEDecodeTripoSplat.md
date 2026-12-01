> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# TripoSplat 解码（VAEDecodeTripoSplat）

<div class="node-meta"><code>VAEDecodeTripoSplat</code><span>model/latent/triposplat</span><span>角色：高斯泼溅</span></div>

将 TripoSplat 潜空间表示解码为 3D 高斯泼溅。此节点接收来自 TripoSplat 模型的采样潜变量，并将其重建为一组 3D 高斯体，可通过修改生成的高斯体数量来调整其密度。

## 参数

| 参数              | 类型           | 默认 / 范围                | 说明                                                                                             |
| --------------- | ------------ | ---------------------- | ---------------------------------------------------------------------------------------------- |
| `samples`       | LATENT · 潜空间 | —（连线输入）                | 要解码的潜变量样本。如果样本在潜变量之外还包含嵌套的相机流，则仅解码潜变量流。                                                        |
| `vae`           | VAE · 自编码器   | —（连线输入）                | TripoSplat VAE 解码器                                                                             |
| `num_gaussians` | INT          | 32768 \~ 1048576，步长 32 | 要生成的高斯体数量（四舍五入为 32 的倍数）。262144 与八叉树的点密度匹配；更高值会对相同点进行过采样（密度更高，但没有新细节），并成比例地消耗更多显存/时间。默认值：262144 |
| `seed`          | INT          | ≥ 0                    | 对八叉树点采样器（全局 RNG）进行种子设定，以实现确定性解码。默认值：0                                                          |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| splat | SPLAT | 高斯泼溅 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：RenderSplat / SaveGaussianSplat
- **接线**：上游接 3D 重建结果，输出接 RenderSplat（渲染）或 SaveGaussianSplat（导出 .ply/.splat）。

## 使用案例

从 `samples`、`vae`、`num_gaussians`（262144） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `RenderSplat`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![VAEDecodeTripoSplat 端口与连线示意](/svg/VAEDecodeTripoSplat.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 同类节点

[TripoSplat 采样预览](/nodes/04/TripoSplatSamplingPreview.md)

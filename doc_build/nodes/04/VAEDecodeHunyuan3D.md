> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# VAE解码（Hunyuan3D）（VAEDecodeHunyuan3D）

<div class="node-meta"><code>VAEDecodeHunyuan3D</code><span>model/latent/hunyuan 3d</span><span>角色：体素</span></div>

VAEDecodeHunyuan3D 节点使用 VAE 解码器将潜在表示转换为 3D 体素数据。它通过可配置的分块和分辨率设置，在 VAE 模型中处理潜在样本，以生成适用于 3D 应用的体积数据。

## 参数

| 参数                  | 类型           | 默认 / 范围        | 说明                             |
| ------------------- | ------------ | -------------- | ------------------------------ |
| `samples`           | LATENT · 潜空间 | —（连线输入）        | LATENT。采样器的输入/输出，需 VAE 解码才能看图。 |
| `vae`               | VAE · 自编码器   | —（连线输入）        | 用于解码潜在样本的 VAE 模型               |
| `num_chunks`        | INT          | 1000 \~ 500000 | —                              |
| `octree_resolution` | INT          | 16 \~ 512      | —                              |

## 输出

| 输出    | 类型    | 说明    |
| ----- | ----- | ----- |
| VOXEL | VOXEL | VOXEL |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：Mesh 生成 / 贴图烘焙
- **接线**：输出体素数据，接网格生成或贴图烘焙节点，是 3D 生成链的中间表示。

## 使用案例

从 `samples`、`vae`、`num_chunks`（8000） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `Mesh 生成`。输出类型是 VOXEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![VAEDecodeHunyuan3D 端口与连线示意](/svg/VAEDecodeHunyuan3D.svg)

## 同类节点

[空Latent图像（Hunyuan3Dv2）](/nodes/04/EmptyLatentHunyuan3Dv2.md)

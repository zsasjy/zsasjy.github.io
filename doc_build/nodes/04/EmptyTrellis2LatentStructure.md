> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# EmptyTrellis2LatentStructure（EmptyTrellis2LatentStructure）

<div class="node-meta"><code>EmptyTrellis2LatentStructure</code><span>model/latent/trellis</span><span>角色：潜空间创建</span></div>

此节点为 Trellis2 模型创建一个空的潜在结构，其中所有值均设为零。它生成一个带有 32 个通道、分辨率为 16×16×16 的空白 3D 潜在张量，大小适合批次中指定的项目数量。

## 参数

| 参数           | 类型  | 默认 / 范围   | 说明                 |
| ------------ | --- | --------- | ------------------ |
| `batch_size` | INT | 1 \~ 4096 | 批次中的潜在图像数量（默认值：1）。 |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：—
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `batch_size`（1） 开始填就能跑起来。输出通常接 `VAEDecode`。注意：批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 端口与连线示意

![EmptyTrellis2LatentStructure 端口与连线示意](/svg/EmptyTrellis2LatentStructure.svg)

## 实战提示

- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[VaeDecodeShapeTrellis](/nodes/04/VaeDecodeShapeTrellis.md) · [VaeDecodeStructureTrellis2](/nodes/04/VaeDecodeStructureTrellis2.md) · [VaeDecodeTextureTrellis](/nodes/04/VaeDecodeTextureTrellis.md)

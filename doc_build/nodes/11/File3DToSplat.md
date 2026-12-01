> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 获取 Splat（File3DToSplat）

<div class="node-meta"><code>File3DToSplat</code><span>3d/splat</span><span>角色：高斯泼溅</span></div>

此节点将包含高斯泼溅数据的 3D 文件转换为可在节点图中使用的高斯泼溅格式。它支持 PLY、SPLAT、KSPLAT 和 SPZ 文件格式，文件格式会根据文件内容自动检测。

## 参数

| 参数         | 类型                                                                             | 默认 / 范围 | 说明                                                       |
| ---------- | ------------------------------------------------------------------------------ | ------- | -------------------------------------------------------- |
| `model_3d` | FILE_3D,FILE_3D_SPLAT_ANY,FILE_3D_PLY,FILE_3D_SPLAT,FILE_3D_KSPLAT,FILE_3D_SPZ | —（连线输入） | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| splat | SPLAT | 高斯泼溅 |

## 怎么接

- **上游**：3D 生成模型 / File3DToSplat
- **下游**：RenderSplat / SaveGaussianSplat
- **接线**：上游接 3D 重建结果，输出接 RenderSplat（渲染）或 SaveGaussianSplat（导出 .ply/.splat）。

## 使用案例

从 `model_3d` 开始填就能跑起来。典型接法：`3D 生成模型` → 本节点 → `RenderSplat`。输出类型是 SPLAT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![File3DToSplat 端口与连线示意](/svg/File3DToSplat.svg)

## 同类节点

[获取 Splat 数量](/nodes/11/GetSplatCount.md) · [合并 Splats](/nodes/11/MergeSplat.md) · [渲染 Splat](/nodes/11/RenderSplat.md) · [创建 3D 文件（由 Splat）](/nodes/11/SplatToFile3D.md) · [从 Splat 提取网格](/nodes/11/SplatToMesh.md) · [变换 Splat](/nodes/11/TransformSplat.md)

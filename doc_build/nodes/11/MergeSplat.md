> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 合并 Splats（MergeSplat）

<div class="node-meta"><code>MergeSplat</code><span>3d/splat</span><span>角色：高斯泼溅</span></div>

合并高斯泼溅节点通过连接多个高斯泼溅模型的数据，将其合并为单个泼溅。这对于合并使用不同种子生成的同一潜变量的多个解码结果非常有用，可以在创建3D网格时增加表面密度并提高质量。

## 参数

| 参数       | 类型                | 默认 / 范围 | 说明 |
| -------- | ----------------- | ------- | -- |
| `splats` | COMFY_AUTOGROW_V3 | —（连线输入） | —  |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| splat | SPLAT | 高斯泼溅 |

## 怎么接

- **上游**：3D 生成模型 / File3DToSplat
- **下游**：RenderSplat / SaveGaussianSplat
- **接线**：上游接 3D 重建结果，输出接 RenderSplat（渲染）或 SaveGaussianSplat（导出 .ply/.splat）。

## 使用案例

从 `splats` 开始填就能跑起来。典型接法：`3D 生成模型` → 本节点 → `RenderSplat`。输出类型是 SPLAT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![MergeSplat 端口与连线示意](/svg/MergeSplat.svg)

## 同类节点

[获取 Splat](/nodes/11/File3DToSplat.md) · [获取 Splat 数量](/nodes/11/GetSplatCount.md) · [渲染 Splat](/nodes/11/RenderSplat.md) · [创建 3D 文件（由 Splat）](/nodes/11/SplatToFile3D.md) · [从 Splat 提取网格](/nodes/11/SplatToMesh.md) · [变换 Splat](/nodes/11/TransformSplat.md)

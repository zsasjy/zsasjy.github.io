> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 获取 Splat 数量（GetSplatCount）

<div class="node-meta"><code>GetSplatCount</code><span>3d/splat</span><span>角色：高斯泼溅</span></div>

获取 Splat 计数节点返回 splat 批次中的 splat（高斯点）总数，该计数是对批次中所有项目求和得出的。它会在提供 splat 数量的同时，将原始 splat 数据原样传递出去。

## 参数

| 参数      | 类型           | 默认 / 范围 | 说明               |
| ------- | ------------ | ------- | ---------------- |
| `splat` | SPLAT · 高斯泼溅 | —（连线输入） | 原始 splat 数据，原样传递 |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| splat | SPLAT | 高斯泼溅 |
| count | INT   | 整数   |

## 怎么接

- **上游**：3D 重建 / File3DToSplat
- **下游**：RenderSplat / SaveGaussianSplat
- **接线**：上游接 3D 重建结果，输出接 RenderSplat（渲染）或 SaveGaussianSplat（导出 .ply/.splat）。

## 使用案例

从 `splat` 开始填就能跑起来。典型接法：`3D 重建` → 本节点 → `RenderSplat`。输出类型是 SPLAT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![GetSplatCount 端口与连线示意](/svg/GetSplatCount.svg)

## 同类节点

[获取 Splat](/nodes/11/File3DToSplat.md) · [合并 Splats](/nodes/11/MergeSplat.md) · [渲染 Splat](/nodes/11/RenderSplat.md) · [创建 3D 文件（由 Splat）](/nodes/11/SplatToFile3D.md) · [从 Splat 提取网格](/nodes/11/SplatToMesh.md) · [变换 Splat](/nodes/11/TransformSplat.md)

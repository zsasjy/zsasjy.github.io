> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 变换 Splat（TransformSplat）

<div class="node-meta"><code>TransformSplat</code><span>3d/splat</span><span>角色：高斯泼溅</span></div>

Transform Splat 节点可对高斯泼溅（gaussian splat）应用平移、旋转和缩放变换。该节点将整个泼溅作为一个整体进行移动、旋转和缩放，当应用非均匀缩放时，还会对每个高斯泼溅进行重塑以获得精确结果。

## 参数

| 参数            | 类型           | 默认 / 范围                 | 说明                         |
| ------------- | ------------ | ----------------------- | -------------------------- |
| `splat`       | SPLAT · 高斯泼溅 | —（连线输入）                 | 经过变换的高斯泼溅，包含更新后的位置、缩放和旋转信息 |
| `translate_x` | FLOAT        | -100.0 \~ 100.0，步长 0.01 | —                          |
| `translate_y` | FLOAT        | -100.0 \~ 100.0，步长 0.01 | —                          |
| `translate_z` | FLOAT        | -100.0 \~ 100.0，步长 0.01 | —                          |
| `rotate_x`    | FLOAT        | -360.0 \~ 360.0，步长 1.0  | —                          |
| `rotate_y`    | FLOAT        | -360.0 \~ 360.0，步长 1.0  | —                          |
| `rotate_z`    | FLOAT        | -360.0 \~ 360.0，步长 1.0  | —                          |
| `scale_x`     | FLOAT        | 0.01 \~ 100.0，步长 0.01   | 整体缩放比例。                    |
| `scale_y`     | FLOAT        | 0.01 \~ 100.0，步长 0.01   | 整体缩放比例。                    |
| `scale_z`     | FLOAT        | 0.01 \~ 100.0，步长 0.01   | 整体缩放比例。                    |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| splat | SPLAT | 高斯泼溅 |

## 怎么接

- **上游**：3D 重建 / File3DToSplat
- **下游**：RenderSplat / SaveGaussianSplat
- **接线**：上游接 3D 重建结果，输出接 RenderSplat（渲染）或 SaveGaussianSplat（导出 .ply/.splat）。

## 使用案例

从 `splat`、`translate_x`（0.0）、`translate_y`（0.0） 开始填就能跑起来。典型接法：`3D 重建` → 本节点 → `RenderSplat`。输出类型是 SPLAT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![TransformSplat 端口与连线示意](/svg/TransformSplat.svg)

## 同类节点

[获取 Splat](/nodes/11/File3DToSplat.md) · [获取 Splat 数量](/nodes/11/GetSplatCount.md) · [合并 Splats](/nodes/11/MergeSplat.md) · [渲染 Splat](/nodes/11/RenderSplat.md) · [创建 3D 文件（由 Splat）](/nodes/11/SplatToFile3D.md) · [从 Splat 提取网格](/nodes/11/SplatToMesh.md)

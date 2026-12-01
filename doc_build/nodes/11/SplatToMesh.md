> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 从 Splat 提取网格（SplatToMesh）

<div class="node-meta"><code>SplatToMesh</code><span>3d/splat</span><span>角色：3D 网格</span></div>

此节点将 3D 高斯泼溅转换为彩色网格表面。其工作原理是将高斯体光栅化到密度网格上，在选定的密度水平提取等值面，然后应用可选的平滑和清理操作，生成干净的彩色三角网格。

## 参数

| 参数              | 类型           | 默认 / 范围            | 说明            |
| --------------- | ------------ | ------------------ | ------------- |
| `splat`         | SPLAT · 高斯泼溅 | —（连线输入）            | 要转换为网格的输入高斯泼溅 |
| `resolution`    | INT          | 64 \~ 768，步长 16    | —             |
| `kernel`        | INT          | 1 \~ 8             | —             |
| `smooth`        | INT          | 0 \~ 60            | 对遮罩边界做均值平滑。   |
| `level`         | FLOAT        | 0.0 \~ 2.0，步长 0.01 | —             |
| `min_component` | INT          | 0 \~ 100000，步长 50  | 随机/限制范围下界。    |
| `min_opacity`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 随机/限制范围下界。    |
| `color_sharpen` | FLOAT        | 1.0 \~ 8.0，步长 0.5  | 支持十六进制或预设色名。  |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| mesh | MESH | 网格 |

## 怎么接

- **上游**：3D 重建 / File3DToSplat
- **下游**：SaveGLB / RenderMesh
- **接线**：上游接 3D 生成模型或 Load3D，输出接 RenderMesh（出图）、SaveGLB（导出）或下一个网格处理节点；注意单位与坐标系保持一致。

## 使用案例

从 `splat`、`resolution`（384）、`kernel`（5） 开始填就能跑起来。典型接法：`3D 重建` → 本节点 → `SaveGLB`。输出类型是 MESH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SplatToMesh 端口与连线示意](/svg/SplatToMesh.svg)

## 同类节点

[获取 Splat](/nodes/11/File3DToSplat.md) · [获取 Splat 数量](/nodes/11/GetSplatCount.md) · [合并 Splats](/nodes/11/MergeSplat.md) · [渲染 Splat](/nodes/11/RenderSplat.md) · [创建 3D 文件（由 Splat）](/nodes/11/SplatToFile3D.md) · [变换 Splat](/nodes/11/TransformSplat.md)

> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 将纹理应用到网格（ApplyTextureToMesh）

<div class="node-meta"><code>ApplyTextureToMesh</code><span>3d/texturing</span><span>角色：3D 网格</span></div>

此节点将烘焙后的纹理图像附加到网格的 UV 布局上，以便它们可以通过 SaveGLB 节点与网格一起导出。请向它提供与烘焙纹理时相同的 UV 展开网格，以及烘焙后的图像贴图。可选的 `metallic`、`roughness` 和 `occlusion` 贴图会打包到单个 ORM 纹理中；如果提供法线贴图，还会存储正确着色所需的平滑顶点法线和切线基。

## 参数

| 参数               | 类型         | 默认 / 范围 | 说明                                                                     |
| ---------------- | ---------- | ------- | ---------------------------------------------------------------------- |
| `mesh`           | MESH · 网格  | —（连线输入） | 已附加纹理图像到其 UV 布局的输入网格，可供 SaveGLB 保存。                                    |
| `base_color`     | IMAGE · 图像 | —（连线输入） | 烘焙后的基础颜色图像。存储为网格的纹理，并限制在 0-1 范围内。                                      |
| `metallic`（选填）   | IMAGE · 图像 | —（连线输入） | 烘焙后的金属度贴图。用作组合 ORM 纹理的蓝色通道；未提供时默认为 0。                                  |
| `roughness`（选填）  | IMAGE · 图像 | —（连线输入） | 烘焙后的粗糙度贴图。用作组合 ORM 纹理的绿色通道；未提供时默认为 1。                                  |
| `occlusion`（选填）  | IMAGE · 图像 | —（连线输入） | 烘焙后的环境光遮蔽贴图。用作组合 ORM 纹理的红色通道；未提供时默认为 1。提供后，ORM 纹理还会被标记为 SaveGLB 的遮蔽纹理。 |
| `normal_map`（选填） | IMAGE · 图像 | —（连线输入） | 烘焙后的切线空间法线贴图。提供后，节点会重新计算逐顶点切线，并导出平滑顶点法线，以便法线贴图正确着色。                    |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| mesh | MESH | 网格 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：SaveGLB / RenderMesh
- **接线**：上游接 3D 生成模型或 Load3D，输出接 RenderMesh（出图）、SaveGLB（导出）或下一个网格处理节点；注意单位与坐标系保持一致。

## 使用案例

从 `mesh`、`base_color` 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `SaveGLB`。输出类型是 MESH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ApplyTextureToMesh 端口与连线示意](/svg/ApplyTextureToMesh.svg)

## 同类节点

[烘焙环境光遮蔽](/nodes/11/BakeAmbientOcclusion.md) · [从网格烘焙法线贴图](/nodes/11/BakeNormalMapFromMesh.md) · [从体素烘焙纹理](/nodes/11/BakeTextureFromVoxel.md) · [网格纹理转图像](/nodes/11/MeshTextureToImage.md) · [渲染 UV 图集](/nodes/11/RenderUVAtlas.md) · [展开网格 UV](/nodes/11/UnwrapMesh.md)

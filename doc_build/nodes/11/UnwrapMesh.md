> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 展开网格 UV（UnwrapMesh）

<div class="node-meta"><code>UnwrapMesh</code><span>3d/texturing</span><span>角色：3D 网格</span></div>

为 3D 网格生成 UV 图集。网格表面会被分割成多个展开块（chart），每个展开块被展平到二维，随后这些展平后的展开块被打包到一个 \[0,1] 范围的 UV 图集中。位于展开块接缝上的顶点会被复制（每个展开块一份，位置相同，但拥有各自的 UV），因此输出网格的顶点数可能多于输入网格，且输出面数可能与输入不同。

## 参数

| 参数              | 类型        | 默认 / 范围              | 说明                                                                       |
| --------------- | --------- | -------------------- | ------------------------------------------------------------------------ |
| `mesh`          | MESH · 网格 | —（连线输入）              | 输入网格，生成范围为 \[0,1] 的 UV 图集。接缝顶点会被复制，因此输出顶点数可能超过输入。输入网格的顶点颜色和纹理会保留。        |
| `segmenter`     | COMBO     | pec、adaptive         | —                                                                        |
| `resolution`    | INT       | 0 \~ 8192，步长 256     | —                                                                        |
| `padding`       | INT       | 0 \~ 16              | 框与内容之间的留白。                                                               |
| `weld_distance` | FLOAT     | 0.0 \~ 1.0，步长 0.0001 | 重合顶点合并半径，表示为网格范围的比例（0 = 自动）。如果得到按三角形划分的展开块（未焊接的输入），请提高到约 0.001。（默认值：0.0） |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| mesh | MESH | 网格 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：SaveGLB / RenderMesh
- **接线**：上游接 3D 生成模型或 Load3D，输出接 RenderMesh（出图）、SaveGLB（导出）或下一个网格处理节点；注意单位与坐标系保持一致。

## 使用案例

从 `mesh`、`segmenter`（pec）、`resolution`（1024） 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `SaveGLB`。输出类型是 MESH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![UnwrapMesh 端口与连线示意](/svg/UnwrapMesh.svg)

## 同类节点

[将纹理应用到网格](/nodes/11/ApplyTextureToMesh.md) · [烘焙环境光遮蔽](/nodes/11/BakeAmbientOcclusion.md) · [从网格烘焙法线贴图](/nodes/11/BakeNormalMapFromMesh.md) · [从体素烘焙纹理](/nodes/11/BakeTextureFromVoxel.md) · [网格纹理转图像](/nodes/11/MeshTextureToImage.md) · [渲染 UV 图集](/nodes/11/RenderUVAtlas.md)

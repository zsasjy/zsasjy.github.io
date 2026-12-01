> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 烘焙环境光遮蔽（BakeAmbientOcclusion）

<div class="node-meta"><code>BakeAmbientOcclusion</code><span>3d/texturing</span><span>角色：图像处理</span></div>

将高模网格的环境光遮蔽贴图烘焙到低模网格的 UV 布局中。输出是一张灰度图像，其中白色纹素表示开放区域，深色纹素表示缝隙；它用于 Apply Texture To Mesh 节点的 `occlusion` 输入。连接已展开 UV 的低模网格及其减面来源的高模网格。

## 参数

| 参数             | 类型        | 默认 / 范围                 | 说明                                                          |
| -------------- | --------- | ----------------------- | ----------------------------------------------------------- |
| `low_poly`     | MESH · 网格 | —（连线输入）                 | 要烘焙到的已展开 UV 的低模网格。必须具有 UV；如果缺失，节点会报错。                       |
| `high_poly`    | MESH · 网格 | —（连线输入）                 | 低模进行减面所依据的高模网格，用作遮蔽的源几何体。                                   |
| `resolution`   | INT       | 64 \~ 8192，步长 64        | 纹理分辨率（像素）；每个纹素会接收一个遮蔽值。默认：1024。                             |
| `samples`      | INT       | 4 \~ 1024，步长 4          | 每个纹素的射线数量。越多越平滑，也越慢。如果有颗粒感，请提高此值。默认：64。                     |
| `max_distance` | FLOAT     | 0.01 \~ 2.0，步长 0.01     | 射线长度，以包围盒对角线长度的比例表示。越小，遮蔽越紧凑、越局部。默认：0.5。                    |
| `strength`     | FLOAT     | 0.0 \~ 2.0，步长 0.05      | 缩放遮蔽程度。大于 1 会变暗，小于 1 会变亮。默认：1.0。                            |
| `bias`         | FLOAT     | 0.0001 \~ 0.2，步长 0.0005 | 射线起点从表面抬起的距离，以包围盒对角线长度的比例表示。如果平整表面也出现深色斑块/孔洞，请提高此值。默认：0.01。 |

## 输出

| 输出        | 类型    | 说明 |
| --------- | ----- | -- |
| occlusion | IMAGE | 图像 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `low_poly`、`high_poly`、`resolution`（1024） 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![BakeAmbientOcclusion 端口与连线示意](/svg/BakeAmbientOcclusion.svg)

## 同类节点

[将纹理应用到网格](/nodes/11/ApplyTextureToMesh.md) · [从网格烘焙法线贴图](/nodes/11/BakeNormalMapFromMesh.md) · [从体素烘焙纹理](/nodes/11/BakeTextureFromVoxel.md) · [网格纹理转图像](/nodes/11/MeshTextureToImage.md) · [渲染 UV 图集](/nodes/11/RenderUVAtlas.md) · [展开网格 UV](/nodes/11/UnwrapMesh.md)

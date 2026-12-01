> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 从网格烘焙法线贴图（BakeNormalMapFromMesh）

<div class="node-meta"><code>BakeNormalMapFromMesh</code><span>3d/texturing</span><span>角色：图像处理</span></div>

此节点将高多边形网格的切线空间法线贴图烘焙到低多边形网格的 UV 布局上，以捕捉在简化过程中丢失的表面细节。连接已展开 UV 的低多边形网格及其来源的高多边形网格，节点会输出一张可直接用于 Apply Texture To Mesh 的 `normal_map` 输入的图像。

## 参数

| 参数                 | 类型           | 默认 / 范围               | 说明                                                              |
| ------------------ | ------------ | --------------------- | --------------------------------------------------------------- |
| `low_poly`         | MESH · 网格    | —（连线输入）               | 接收烘焙细节的已展开 UV 的低多边形网格。必须已有 UV；此节点从不执行展开。                        |
| `high_poly`        | MESH · 网格    | —（连线输入）               | 其表面细节会被烘焙到低多边形 UV 布局中的高多边形网格。                                   |
| `resolution`       | INT          | 64 \~ 8192，步长 64      | 方形输出法线贴图的边长，单位为像素（默认：1024）。                                     |
| `cage_distance`    | FLOAT        | 0.001 \~ 0.5，步长 0.001 | 表面搜索带，以包围盒对角线长度的比例表示。在重度简化下出现错误/缺失贴片时调高；如果它会跨间隙抓取表面则调低。默认：0.05。 |
| `ignore_backfaces` | BOOLEAN · 布尔 | true / false          | 跳过背向纹素的高多边形表面，这样裂缝/封闭空间就不会抓取到对面的壁面。仅当高多边形绕序不一致时才禁用。默认：true。     |

## 输出

| 输出         | 类型    | 说明 |
| ---------- | ----- | -- |
| normal_map | IMAGE | 图像 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `low_poly`、`high_poly`、`resolution`（1024） 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![BakeNormalMapFromMesh 端口与连线示意](/svg/BakeNormalMapFromMesh.svg)

## 同类节点

[将纹理应用到网格](/nodes/11/ApplyTextureToMesh.md) · [烘焙环境光遮蔽](/nodes/11/BakeAmbientOcclusion.md) · [从体素烘焙纹理](/nodes/11/BakeTextureFromVoxel.md) · [网格纹理转图像](/nodes/11/MeshTextureToImage.md) · [渲染 UV 图集](/nodes/11/RenderUVAtlas.md) · [展开网格 UV](/nodes/11/UnwrapMesh.md)

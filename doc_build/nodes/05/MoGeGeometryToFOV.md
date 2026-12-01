> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 从 MoGe 几何数据获取视场（MoGeGeometryToFOV）

<div class="node-meta"><code>MoGeGeometryToFOV</code><span>image/geometry estimation</span><span>角色：数值读取</span></div>

此节点从存储在 MoGe 几何对象中的相机内参推导出视场角（FOV）和焦距。它能够以度或弧度返回垂直、水平或对角线 FOV。例如，垂直 FOV 输出可用于馈送给 SAM3DBody_Predict 节点。

## 参数

| 参数              | 类型            | 默认 / 范围                      | 说明                                                                          |
| --------------- | ------------- | ---------------------------- | --------------------------------------------------------------------------- |
| `moge_geometry` | MOGE_GEOMETRY | —（连线输入）                      | MoGe 几何对象。它必须包含内参矩阵，以及 `image`、`points` 或 `depth` 数据中的至少一项，用于读取像素高度以完成焦距换算。 |
| `axis`          | COMBO         | vertical、horizontal、diagonal | —                                                                           |
| `unit`          | COMBO         | degrees、radians              | —                                                                           |

## 输出

| 输出           | 类型    | 说明 |
| ------------ | ----- | -- |
| fov          | FLOAT | 浮点 |
| focal_pixels | FLOAT | 浮点 |

## 怎么接

- **上游**：图像/潜空间/视频数据
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `moge_geometry`、`axis`（vertical）、`unit`（degrees） 开始填就能跑起来。典型接法：`图像` → 本节点 → `任何 INT 参数口`。输出类型是 FLOAT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![MoGeGeometryToFOV 端口与连线示意](/svg/MoGeGeometryToFOV.svg)

## 同类节点

[将DA3几何体转换为网格](/nodes/05/DA3GeometryToMesh.md) · [运行 Depth Anything 3](/nodes/05/DA3Inference.md) · [渲染 Depth Anything 3](/nodes/05/DA3Render.md) · [Marigold V2 后处理](/nodes/05/MarigoldV2PostProcess.md) · [MoGe 推理](/nodes/05/MoGeInference.md) · [MoGe 全景推理](/nodes/05/MoGePanoramaInference.md) · [MoGe 点云映射到网格](/nodes/05/MoGePointMapToMesh.md) · [MoGe 渲染](/nodes/05/MoGeRender.md)

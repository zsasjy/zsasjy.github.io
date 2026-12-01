> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# MoGe 推理（MoGeInference）

<div class="node-meta"><code>MoGeInference</code><span>image/geometry estimation</span><span>角色：功能节点</span></div>

对图像运行 MoGe 以估计深度和几何。此节点通过 MoGe 模型处理输入图像，以生成 3D 点云、深度图、相机内参、掩码和表面法线。

## 参数

| 参数                 | 类型           | 默认 / 范围             | 说明                                                                                      |
| ------------------ | ------------ | ------------------- | --------------------------------------------------------------------------------------- |
| `moge_model`       | MOGE_MODEL   | —（连线输入）             | 用于推理的 MoGe 模型。                                                                          |
| `image`            | IMAGE · 图像   | —（连线输入）             | 用于深度和几何估计的输入图像。仅使用前三个颜色通道 (RGB)。                                                        |
| `resolution_level` | INT          | 0 \~ 9              | 控制处理分辨率。0 = 最快，9 = 最精细。（默认：9）                                                           |
| `fov_x_degrees`    | FLOAT        | 0.0 \~ 170.0，步长 0.1 | （高级）源相机的水平视场角。设置用于将深度图反投影到 3D 的焦距。0 = 从预测点自动恢复。（默认：0.0）                                 |
| `batch_size`       | INT          | 1 \~ 64             | 每次推理调用的图像数量。如果在长视频/图像集上遇到 OOM，请降低该值。（默认：4）                                              |
| `force_projection` | BOOLEAN · 布尔 | true / false        | （高级）强制投影预测点。（默认：True）                                                                   |
| `apply_mask`       | BOOLEAN · 布尔 | true / false        | （高级）将被掩码排除（天空/无效）的像素在点和深度中设为 inf，以便网格化时将其剔除。禁用以在所有位置保留原始预测几何；掩码仍会单独返回。（默认：True）         |
| `refine_steps`     | INT          | 0 \~ 8              | （高级）仅 MoGe-3：对预测深度执行稀疏体积精修多遍处理。更多遍处理能以大致线性的成本锐化细节和边缘。0 禁用精修。MoGe-1 / MoGe-2 忽略此项。（默认：3） |

## 输出

| 输出            | 类型            | 说明            |
| ------------- | ------------- | ------------- |
| moge_geometry | MOGE_GEOMETRY | MOGE_GEOMETRY |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：上游由 同类型上游 提供 `moge_model`，输出 `moge_geometry`（MOGE_GEOMETRY） 交给 同类型下游。

## 使用案例

从 `moge_model`、`image`、`resolution_level`（9） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。注意：批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 端口与连线示意

![MoGeInference 端口与连线示意](/svg/MoGeInference.svg)

## 实战提示

- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[将DA3几何体转换为网格](/nodes/05/DA3GeometryToMesh.md) · [运行 Depth Anything 3](/nodes/05/DA3Inference.md) · [渲染 Depth Anything 3](/nodes/05/DA3Render.md) · [Marigold V2 后处理](/nodes/05/MarigoldV2PostProcess.md) · [从 MoGe 几何数据获取视场](/nodes/05/MoGeGeometryToFOV.md) · [MoGe 全景推理](/nodes/05/MoGePanoramaInference.md) · [MoGe 点云映射到网格](/nodes/05/MoGePointMapToMesh.md) · [MoGe 渲染](/nodes/05/MoGeRender.md)

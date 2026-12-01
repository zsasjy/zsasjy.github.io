> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Marigold V2 后处理（MarigoldV2PostProcess）

<div class="node-meta"><code>MarigoldV2PostProcess</code><span>image/geometry estimation</span><span>角色：图像处理</span></div>

此节点将解码后的 Marigold V2 预测转换为可查看的图像。它接收原始预测张量，并根据预测类型进行格式化：归一化深度（近处物体显得明亮）、单位长度表面法线或 sRGB 反照率。

## 参数

| 参数           | 类型         | 默认 / 范围              | 说明                                                                                                                                                       |
| ------------ | ---------- | -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `image`      | IMAGE · 图像 | —（连线输入）              | 以所选表示形式处理后的图像：归一化深度（灰度重复到三个通道）、单位表面法线或 sRGB 反照率。                                                                                                         |
| `prediction` | COMBO      | depth、normals、albedo | 输入中包含的预测类型，它决定数据如何转换。`"depth"` 会归一化深度值，使近处表面明亮、远处表面黑暗，然后将结果复制到三个颜色通道。`"normals"` 会将值重新缩放到 -1..1 范围，将它们归一化为单位表面法线，并映射回 0..1。`"albedo"` 会对值应用线性到 sRGB 的转换。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`prediction`（depth、normals、albedo） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![MarigoldV2PostProcess 端口与连线示意](/svg/MarigoldV2PostProcess.svg)

## 同类节点

[将DA3几何体转换为网格](/nodes/05/DA3GeometryToMesh.md) · [运行 Depth Anything 3](/nodes/05/DA3Inference.md) · [渲染 Depth Anything 3](/nodes/05/DA3Render.md) · [从 MoGe 几何数据获取视场](/nodes/05/MoGeGeometryToFOV.md) · [MoGe 推理](/nodes/05/MoGeInference.md) · [MoGe 全景推理](/nodes/05/MoGePanoramaInference.md) · [MoGe 点云映射到网格](/nodes/05/MoGePointMapToMesh.md) · [MoGe 渲染](/nodes/05/MoGeRender.md)

> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 体素到网格（基础）（VoxelToMeshBasic）

<div class="node-meta"><code>VoxelToMeshBasic</code><span>3d</span><span>角色：3D 网格</span></div>

VoxelToMeshBasic 节点将 3D 体素数据转换为网格几何体。它通过应用阈值来处理体素体积，以确定体积的哪些部分会成为生成网格中的实体表面。该节点输出包含顶点和面的完整网格结构，可用于 3D 渲染和建模。

## 参数

| 参数          | 类型    | 默认 / 范围             | 说明             |
| ----------- | ----- | ------------------- | -------------- |
| `voxel`     | VOXEL | —（连线输入）             | —              |
| `threshold` | FLOAT | -1.0 \~ 1.0，步长 0.01 | 超过该值的像素被保留为白色。 |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| MESH | MESH | 网格 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：SaveGLB / RenderMesh
- **接线**：上游接 3D 生成模型或 Load3D，输出接 RenderMesh（出图）、SaveGLB（导出）或下一个网格处理节点；注意单位与坐标系保持一致。

## 使用案例

从 `voxel`、`threshold`（0.6） 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `SaveGLB`。输出类型是 MESH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![VoxelToMeshBasic 端口与连线示意](/svg/VoxelToMeshBasic.svg)

## 同类节点

[加载3D](/nodes/11/Load3D.md) · [预览3D](/nodes/11/Preview3D.md) · [保存GLB](/nodes/11/SaveGLB.md) · [保存 Splat](/nodes/11/SaveGaussianSplat.md) · [创建 3D 动画文件](/nodes/11/BuildPoseFile.md) · [Compose Camera Angle Prompt](/nodes/11/CameraAngle.md) · [创建相机信息](/nodes/11/CreateCameraInfo.md) · [获取 3D 组件](/nodes/11/Get3DComponents.md) · [加载3D（高级）](/nodes/11/Load3DAdvanced.md) · [创建 3D 文件（来自网格）](/nodes/11/MeshToFile3D.md) · [3D 预览（高级）](/nodes/11/Preview3DAdvanced.md) · [预览 Splat](/nodes/11/PreviewGaussianSplat.md)

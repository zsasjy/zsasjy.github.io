> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 获取 3D 组件（Get3DComponents）

<div class="node-meta"><code>Get3DComponents</code><span>3d</span><span>角色：3D 网格</span></div>

Get3DComponents 会将 3D 模型文件（GLB、GLTF、OBJ 或 STL）解析为可编辑网格，可供 decimate、remesh、UV unwrap 和 bake 等网格处理节点使用。所有场景节点和图元都会合并为一个网格，并应用各自的变换；纹理和材质设置来自第一个材质。它是 MeshToFile3D 节点的对应节点。

## 参数

| 参数         | 类型                                                       | 默认 / 范围 | 说明                                                     |
| ---------- | -------------------------------------------------------- | ------- | ------------------------------------------------------ |
| `model_3d` | FILE_3D_GLB,FILE_3D_GLTF,FILE_3D_OBJ,FILE_3D_STL,FILE_3D | —（连线输入） | 来自 Load 3D 或其他 3D 节点的 3D 模型文件。不支持 FBX/USDZ——请先转换为 GLB。 |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| mesh | MESH | 网格 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：SaveGLB / RenderMesh
- **接线**：上游接 3D 生成模型或 Load3D，输出接 RenderMesh（出图）、SaveGLB（导出）或下一个网格处理节点；注意单位与坐标系保持一致。

## 使用案例

从 `model_3d` 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `SaveGLB`。输出类型是 MESH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![Get3DComponents 端口与连线示意](/svg/Get3DComponents.svg)

## 同类节点

[加载3D](/nodes/11/Load3D.md) · [预览3D](/nodes/11/Preview3D.md) · [保存GLB](/nodes/11/SaveGLB.md) · [保存 Splat](/nodes/11/SaveGaussianSplat.md) · [创建 3D 动画文件](/nodes/11/BuildPoseFile.md) · [Compose Camera Angle Prompt](/nodes/11/CameraAngle.md) · [创建相机信息](/nodes/11/CreateCameraInfo.md) · [加载3D（高级）](/nodes/11/Load3DAdvanced.md) · [创建 3D 文件（来自网格）](/nodes/11/MeshToFile3D.md) · [3D 预览（高级）](/nodes/11/Preview3DAdvanced.md) · [预览 Splat](/nodes/11/PreviewGaussianSplat.md) · [预览点云](/nodes/11/PreviewPointCloud.md)

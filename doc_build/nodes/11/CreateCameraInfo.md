> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 创建相机信息（CreateCameraInfo）

<div class="node-meta"><code>CreateCameraInfo</code><span>3d</span><span>角色：功能节点</span></div>

创建相机信息节点用于构建3D渲染所需的相机信息结构。它支持三种相机定义模式：轨道模式（围绕目标点的偏航/俯仰/距离）、注视模式（显式世界坐标）和四元数模式（位置加旋转）。坐标系采用右手坐标系，Y轴为向上轴。

## 参数

| 参数                      | 类型                    | 默认 / 范围                   | 说明            |
| ----------------------- | --------------------- | ------------------------- | ------------- |
| `mode`                  | COMFY_DYNAMICCOMBO_V3 | —（连线输入）                   | —             |
| `target_x`              | FLOAT                 | -1000.0 \~ 1000.0，步长 0.01 | —             |
| `target_y`              | FLOAT                 | -1000.0 \~ 1000.0，步长 0.01 | —             |
| `target_z`              | FLOAT                 | -1000.0 \~ 1000.0，步长 0.01 | —             |
| `roll`                  | FLOAT                 | -180.0 \~ 180.0，步长 1.0    | —             |
| `fov`                   | FLOAT                 | 1.0 \~ 120.0，步长 1.0       | 焦距的反向表达，越大越广。 |
| `zoom`                  | FLOAT                 | 0.01 \~ 100.0，步长 0.01     | 相机推拉或视场缩放倍数。  |
| `camera_type`           | COMBO                 | perspective、orthographic  | —             |
| `camera_info_state`（选填） | CAMERA_INFO_STATE     | —（连线输入）                   | —             |

## 输出

| 输出          | 类型            | 说明            |
| ----------- | ------------- | ------------- |
| camera_info | LOAD3D_CAMERA | LOAD3D_CAMERA |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：上游由 同类型上游 提供 `mode`，输出 `camera_info`（LOAD3D_CAMERA） 交给 同类型下游。

## 使用案例

从 `mode`、`target_x`（0.0）、`target_y`（0.0） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 LOAD3D_CAMERA，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CreateCameraInfo 端口与连线示意](/svg/CreateCameraInfo.svg)

## 同类节点

[加载3D](/nodes/11/Load3D.md) · [预览3D](/nodes/11/Preview3D.md) · [保存GLB](/nodes/11/SaveGLB.md) · [保存 Splat](/nodes/11/SaveGaussianSplat.md) · [创建 3D 动画文件](/nodes/11/BuildPoseFile.md) · [Compose Camera Angle Prompt](/nodes/11/CameraAngle.md) · [获取 3D 组件](/nodes/11/Get3DComponents.md) · [加载3D（高级）](/nodes/11/Load3DAdvanced.md) · [创建 3D 文件（来自网格）](/nodes/11/MeshToFile3D.md) · [3D 预览（高级）](/nodes/11/Preview3DAdvanced.md) · [预览 Splat](/nodes/11/PreviewGaussianSplat.md) · [预览点云](/nodes/11/PreviewPointCloud.md)

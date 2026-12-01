> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 创建 3D 动画文件（BuildPoseFile）

<div class="node-meta"><code>BuildPoseFile</code><span>3d</span><span>角色：功能节点</span></div>

此节点根据姿态数据构建一个可直接保存的 3D 动画文件。您可以导出多种视觉样式的动画 GLB —— 全身网格、仅关节预览、OpenPose 骨架或 SCAIL 胶囊绑定 —— 也可以改为保存 BVH 动作捕捉片段。输出可接入文件保存节点（如 Save 3D Model）以将文件写入磁盘。 ### 通用输入

## 参数

| 参数                     | 类型                             | 默认 / 范围               | 说明                                                                                                            |
| ---------------------- | ------------------------------ | --------------------- | ------------------------------------------------------------------------------------------------------------- |
| `pose_data`            | MHR_POSE_DATA,KIMODO_POSE_DATA | —（连线输入）               | 3D 姿态数据。接受 MHR 姿态数据（模型/形状/表情参数、MHR70 关键点、规范颜色、手部顶点遮罩）或 Kimodo 姿态数据（外部 Y 轴朝上的绑定，带有逐帧预测的顶点和相机）。                 |
| `format`               | COMFY_DYNAMICCOMBO_V3          | —（连线输入）               | 编码容器与编码器组合，如 mp4/h264。                                                                                        |
| `fps`                  | FLOAT                          | 1.0 \~ 240.0，步长 1.0   | 动画帧率。（默认：24.0）                                                                                                |
| `camera_translation`   | COMBO                          | off、centered、absolute | 将 pred_cam_t 烘焙到根骨骼的平移中：'off' = 绑定位置；'centered' = 相对于第 0 帧的增量；'absolute' = 原始值（Z 为相机深度——通常是以米为单位的距离）。（默认：off） |
| `track_index`          | INT                            | -1 \~ 15              | 轨道选择：-1 = 所有轨道；≥0 = 单条轨道。（默认：-1）                                                                              |
| `sam3d_body_model`（选填） | SAM3D_BODY_MODEL               | —（连线输入）               | 可选的 SAM3D 身体模型。对于 'bvh'、'body_mesh' 和 'bones_only' 格式是必需的，除非姿态数据带有骨架覆盖。                                       |

## 输出

| 输出       | 类型      | 说明      |
| -------- | ------- | ------- |
| model_3d | FILE_3D | FILE_3D |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：上游由 同类型上游 提供 `pose_data`，输出 `model_3d`（FILE_3D） 交给 同类型下游。

## 使用案例

从 `pose_data`、`format`、`fps`（24.0） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 FILE_3D，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![BuildPoseFile 端口与连线示意](/svg/BuildPoseFile.svg)

## 同类节点

[加载3D](/nodes/11/Load3D.md) · [预览3D](/nodes/11/Preview3D.md) · [保存GLB](/nodes/11/SaveGLB.md) · [保存 Splat](/nodes/11/SaveGaussianSplat.md) · [Compose Camera Angle Prompt](/nodes/11/CameraAngle.md) · [创建相机信息](/nodes/11/CreateCameraInfo.md) · [获取 3D 组件](/nodes/11/Get3DComponents.md) · [加载3D（高级）](/nodes/11/Load3DAdvanced.md) · [创建 3D 文件（来自网格）](/nodes/11/MeshToFile3D.md) · [3D 预览（高级）](/nodes/11/Preview3DAdvanced.md) · [预览 Splat](/nodes/11/PreviewGaussianSplat.md) · [预览点云](/nodes/11/PreviewPointCloud.md)

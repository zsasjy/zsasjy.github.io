> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 预览3D（Preview3D）

<div class="node-meta"><code>Preview3D</code><span>3d</span><span>角色：输出落盘</span><span class="star">★ 常用节点</span></div>

Preview3D 节点主要用于预览 3D 模型输出。此节点接受两个输入：一个来自 Load3D 节点的 `camera_info`，另一个是 3D 模型文件的路径。模型文件路径必须位于 `ComfyUI/output` 文件夹中。 **支持的格式** 目前，此节点支持多种 3D 文件格式，包括 `.gltf`、`.glb`、`.obj`、`.fbx` 和 `.stl`。 **3D 节点偏好设置** 可以在 ComfyUI 的设置菜单中配置 3D 节点的一些相关偏好设置。请参考以下文档进行相应设置： [设置菜单](https://docs.comfy.org/interface/settings/3d)

- 目前，ComfyUI 前端中与 3D 相关的节点共享同一个画布组件，因此它们的基本操作除了一些功能差异外，大部分是一致的。
- 画布区域包含各种视图操作，例如：
- - 预览视图设置（网格、背景颜色、预览视图）
- - 相机控制：FOV、相机类型

## 参数

| 参数                | 类型                                                                                       | 默认 / 范围 | 说明                         |
| ----------------- | ---------------------------------------------------------------------------------------- | ------- | -------------------------- |
| `model_file`      | STRING,FILE_3D_GLB,FILE_3D_GLTF,FILE_3D_FBX,FILE_3D_OBJ,FILE_3D_STL,FILE_3D_USDZ,FILE_3D | —（连线输入） | `ComfyUI/output/` 下的模型文件路径 |
| `camera_info`（选填） | LOAD3D_CAMERA                                                                            | —（连线输入） | 相机信息                       |
| `bg_image`（选填）    | IMAGE · 图像                                                                               | —（连线输入） | —                          |

## 输出

无输出端口，用于预览或落盘。

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：—（终点）
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

「预览3D」是链路末端节点，本身不再向下游输出。从 `model_file` 开始填就能跑起来。典型上游是 `VAEDecode`。

## 端口与连线示意

![Preview3D 端口与连线示意](/svg/Preview3D.svg)

## 同类节点

[加载3D](/nodes/11/Load3D.md) · [保存GLB](/nodes/11/SaveGLB.md) · [保存 Splat](/nodes/11/SaveGaussianSplat.md) · [创建 3D 动画文件](/nodes/11/BuildPoseFile.md) · [Compose Camera Angle Prompt](/nodes/11/CameraAngle.md) · [创建相机信息](/nodes/11/CreateCameraInfo.md) · [获取 3D 组件](/nodes/11/Get3DComponents.md) · [加载3D（高级）](/nodes/11/Load3DAdvanced.md) · [创建 3D 文件（来自网格）](/nodes/11/MeshToFile3D.md) · [3D 预览（高级）](/nodes/11/Preview3DAdvanced.md) · [预览 Splat](/nodes/11/PreviewGaussianSplat.md) · [预览点云](/nodes/11/PreviewPointCloud.md)

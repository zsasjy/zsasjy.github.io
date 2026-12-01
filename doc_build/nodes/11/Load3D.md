> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载3D（Load3D）

<div class="node-meta"><code>Load3D</code><span>3d</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

Load3D 节点是用于加载和处理 3D 模型文件的核心节点。加载节点时，它会自动从 `ComfyUI/input/3d/` 目录中检索可用的 3D 资源。您也可以使用上传功能上传支持的 3D 文件进行预览。 **支持的格式** 目前，此节点支持多种 3D 文件格式，包括 `.gltf`、`.glb`、`.obj`、`.fbx` 和 `.stl`。 **3D 节点偏好设置** 可以在 ComfyUI 的设置菜单中配置 3D 节点的一些相关偏好设置。请参考以下文档进行相应设置： [设置菜单](https://docs.comfy.org/interface/settings/3d) 除了常规的节点输出外，Load3D 在画布菜单中还有许多与 3D 视图相关的设置。

- Load3D 节点的画布区域包含大量视图操作，包括：
- - 预览视图设置（网格、背景颜色、预览视图）
- - 相机控制：控制视野角度（FOV）、相机类型
- - 全局光照强度：调整光照强度

## 参数

| 参数           | 类型      | 默认 / 范围   | 说明                                                       |
| ------------ | ------- | --------- | -------------------------------------------------------- |
| `model_file` | COMBO   | none      | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `image`      | LOAD_3D | —（连线输入）   | RGB 图像输入；尺寸不一致会被缩放或裁切。                                   |
| `width`      | INT     | 1 \~ 4096 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。             |
| `height`     | INT     | 1 \~ 4096 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                     |

## 输出

| 输出              | 类型                | 说明                |
| --------------- | ----------------- | ----------------- |
| image           | IMAGE             | 图像                |
| mask            | MASK              | 遮罩                |
| mesh_path       | STRING            | 文本                |
| normal          | IMAGE             | 图像                |
| camera_info     | LOAD3D_CAMERA     | LOAD3D_CAMERA     |
| recording_video | VIDEO             | 视频                |
| model_3d        | FILE_3D           | FILE_3D           |
| model_3d_info   | LOAD3D_MODEL_INFO | LOAD3D_MODEL_INFO |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `model_file`（none）、`image`、`width`（1024） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![Load3D 端口与连线示意](/svg/Load3D.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[预览3D](/nodes/11/Preview3D.md) · [保存GLB](/nodes/11/SaveGLB.md) · [保存 Splat](/nodes/11/SaveGaussianSplat.md) · [创建 3D 动画文件](/nodes/11/BuildPoseFile.md) · [Compose Camera Angle Prompt](/nodes/11/CameraAngle.md) · [创建相机信息](/nodes/11/CreateCameraInfo.md) · [获取 3D 组件](/nodes/11/Get3DComponents.md) · [加载3D（高级）](/nodes/11/Load3DAdvanced.md) · [创建 3D 文件（来自网格）](/nodes/11/MeshToFile3D.md) · [3D 预览（高级）](/nodes/11/Preview3DAdvanced.md) · [预览 Splat](/nodes/11/PreviewGaussianSplat.md) · [预览点云](/nodes/11/PreviewPointCloud.md)

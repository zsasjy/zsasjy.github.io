> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 3D 预览（高级）（Preview3DAdvanced）

<div class="node-meta"><code>Preview3DAdvanced</code><span>3d</span><span>角色：输出落盘</span></div>

此节点在 UI 中显示 3D 模型预览，而无需将文件保存到 ComfyUI 输出目录。它将模型保存到临时文件，并传递模型数据、模型信息、相机信息和预览尺寸，以供下游进一步处理。

## 参数

| 参数                  | 类型                                                                                | 默认 / 范围   | 说明                                                       |
| ------------------- | --------------------------------------------------------------------------------- | --------- | -------------------------------------------------------- |
| `model_3d`          | FILE_3D_GLB,FILE_3D_GLTF,FILE_3D_FBX,FILE_3D_OBJ,FILE_3D_STL,FILE_3D_USDZ,FILE_3D | —（连线输入）   | 来自上游 3D 节点的 3D 模型文件。                                     |
| `viewport_state`    | LOAD_3D                                                                           | —（连线输入）   | 包含相机和模型信息的当前视口状态。                                        |
| `width`             | INT                                                                               | 1 \~ 4096 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。             |
| `height`            | INT                                                                               | 1 \~ 4096 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                     |
| `model_3d_info`（选填） | LOAD3D_MODEL_INFO                                                                 | —（连线输入）   | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `camera_info`（选填）   | LOAD3D_CAMERA                                                                     | —（连线输入）   | 机位、焦距、朝向。                                                |

## 输出

| 输出            | 类型                | 说明                |
| ------------- | ----------------- | ----------------- |
| model_3d      | FILE_3D           | FILE_3D           |
| model_3d_info | LOAD3D_MODEL_INFO | LOAD3D_MODEL_INFO |
| camera_info   | LOAD3D_CAMERA     | LOAD3D_CAMERA     |
| width         | INT               | 整数                |
| height        | INT               | 整数                |

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：—（终点）
- **接线**：把 `model_3d` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

从 `model_3d`、`viewport_state`、`width`（1024） 开始填就能跑起来。典型上游是 `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![Preview3DAdvanced 端口与连线示意](/svg/Preview3DAdvanced.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[加载3D](/nodes/11/Load3D.md) · [预览3D](/nodes/11/Preview3D.md) · [保存GLB](/nodes/11/SaveGLB.md) · [保存 Splat](/nodes/11/SaveGaussianSplat.md) · [创建 3D 动画文件](/nodes/11/BuildPoseFile.md) · [Compose Camera Angle Prompt](/nodes/11/CameraAngle.md) · [创建相机信息](/nodes/11/CreateCameraInfo.md) · [获取 3D 组件](/nodes/11/Get3DComponents.md) · [加载3D（高级）](/nodes/11/Load3DAdvanced.md) · [创建 3D 文件（来自网格）](/nodes/11/MeshToFile3D.md) · [预览 Splat](/nodes/11/PreviewGaussianSplat.md) · [预览点云](/nodes/11/PreviewPointCloud.md)

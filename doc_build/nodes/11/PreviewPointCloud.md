> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 预览点云（PreviewPointCloud）

<div class="node-meta"><code>PreviewPointCloud</code><span>3d</span><span>角色：输出落盘</span></div>

预览点云节点允许您在 ComfyUI 界面中查看 3D 点云文件，而无需将其保存到 ComfyUI 输出目录。它会将点云保存到临时位置，并在 3D 预览窗口中显示，同时将模型数据、模型信息、相机信息和预览尺寸传递下去以供进一步处理。

## 参数

| 参数                  | 类型                                  | 默认 / 范围   | 说明         |
| ------------------- | ----------------------------------- | --------- | ---------- |
| `model_3d`          | FILE_3D_POINT_CLOUD_ANY,FILE_3D_PLY | —（连线输入）   | 点云模型数据     |
| `viewport_state`    | LOAD_3D                             | —（连线输入）   | 3D 视口的当前状态 |
| `width`             | INT                                 | 1 \~ 4096 | 预览窗口的宽度    |
| `height`            | INT                                 | 1 \~ 4096 | 预览窗口的高度    |
| `model_3d_info`（选填） | LOAD3D_MODEL_INFO                   | —（连线输入）   | 3D 模型的信息   |
| `camera_info`（选填）   | LOAD3D_CAMERA                       | —（连线输入）   | 3D 视图的相机信息 |

## 输出

| 输出            | 类型                      | 说明                      |
| ------------- | ----------------------- | ----------------------- |
| model_3d      | FILE_3D_POINT_CLOUD_ANY | FILE_3D_POINT_CLOUD_ANY |
| model_3d_info | LOAD3D_MODEL_INFO       | LOAD3D_MODEL_INFO       |
| camera_info   | LOAD3D_CAMERA           | LOAD3D_CAMERA           |
| width         | INT                     | 整数                      |
| height        | INT                     | 整数                      |

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：—（终点）
- **接线**：把 `model_3d` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

从 `model_3d`、`viewport_state`、`width`（1024） 开始填就能跑起来。典型上游是 `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![PreviewPointCloud 端口与连线示意](/svg/PreviewPointCloud.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[加载3D](/nodes/11/Load3D.md) · [预览3D](/nodes/11/Preview3D.md) · [保存GLB](/nodes/11/SaveGLB.md) · [保存 Splat](/nodes/11/SaveGaussianSplat.md) · [创建 3D 动画文件](/nodes/11/BuildPoseFile.md) · [Compose Camera Angle Prompt](/nodes/11/CameraAngle.md) · [创建相机信息](/nodes/11/CreateCameraInfo.md) · [获取 3D 组件](/nodes/11/Get3DComponents.md) · [加载3D（高级）](/nodes/11/Load3DAdvanced.md) · [创建 3D 文件（来自网格）](/nodes/11/MeshToFile3D.md) · [3D 预览（高级）](/nodes/11/Preview3DAdvanced.md) · [预览 Splat](/nodes/11/PreviewGaussianSplat.md)

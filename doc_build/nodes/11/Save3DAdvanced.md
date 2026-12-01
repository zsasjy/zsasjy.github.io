> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存 3D（高级）（Save3DAdvanced）

<div class="node-meta"><code>Save3DAdvanced</code><span>3d</span><span>角色：输出落盘</span></div>

将 3D 模型保存到 ComfyUI 输出目录中的文件，并生成已保存场景的预览。它还会将 3D 模型、其在场景中的放置、相机信息以及视口尺寸传递给下游节点。当模型放置或相机信息未连接时，节点使用视口状态中存储的值。

## 参数

| 参数                  | 类型                                                                                | 默认 / 范围   | 说明                                |
| ------------------- | --------------------------------------------------------------------------------- | --------- | --------------------------------- |
| `model_3d`          | FILE_3D_GLB,FILE_3D_GLTF,FILE_3D_FBX,FILE_3D_OBJ,FILE_3D_STL,FILE_3D_USDZ,FILE_3D | —（连线输入）   | 从输入传递过来的 3D 模型文件。                 |
| `filename_prefix`   | STRING                                                                            | 文本        | 用于保存文件名的前缀（默认值："3d/ComfyUI"）。     |
| `viewport_state`    | LOAD_3D                                                                           | —（连线输入）   | 包含相机和模型放置信息的视口状态，通常来自 Load 3D 节点。 |
| `width`             | INT                                                                               | 1 \~ 4096 | 从输入传递过来的渲染宽度值。                    |
| `height`            | INT                                                                               | 1 \~ 4096 | 从输入传递过来的渲染高度值。                    |
| `model_3d_info`（选填） | LOAD3D_MODEL_INFO                                                                 | —（连线输入）   | 场景中每个模型的放置：位置、旋转和缩放（Y 轴向上的世界空间）。  |
| `camera_info`（选填）   | LOAD3D_CAMERA                                                                     | —（连线输入）   | 视口相机信息：位置、注视目标、缩放和类型。             |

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

从 `model_3d`、`filename_prefix`（3d/ComfyUI）、`viewport_state` 开始填就能跑起来。典型上游是 `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![Save3DAdvanced 端口与连线示意](/svg/Save3DAdvanced.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[加载3D](/nodes/11/Load3D.md) · [预览3D](/nodes/11/Preview3D.md) · [保存GLB](/nodes/11/SaveGLB.md) · [保存 Splat](/nodes/11/SaveGaussianSplat.md) · [创建 3D 动画文件](/nodes/11/BuildPoseFile.md) · [Compose Camera Angle Prompt](/nodes/11/CameraAngle.md) · [创建相机信息](/nodes/11/CreateCameraInfo.md) · [获取 3D 组件](/nodes/11/Get3DComponents.md) · [加载3D（高级）](/nodes/11/Load3DAdvanced.md) · [创建 3D 文件（来自网格）](/nodes/11/MeshToFile3D.md) · [3D 预览（高级）](/nodes/11/Preview3DAdvanced.md) · [预览 Splat](/nodes/11/PreviewGaussianSplat.md)

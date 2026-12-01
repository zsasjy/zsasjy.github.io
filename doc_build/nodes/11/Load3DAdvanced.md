> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载3D（高级）（Load3DAdvanced）

<div class="node-meta"><code>Load3DAdvanced</code><span>3d</span><span>角色：数值读取</span></div>

Load 3D (Advanced) 节点从 ComfyUI 的 `input/3d` 目录加载 3D 模型文件，并提供模型数据以及从 3D 查看器视口状态中捕获的模型摆放和相机信息。它支持常见的 3D 文件格式，并允许以像素为单位设置视口的渲染宽度和高度。此节点为实验性节点。

## 参数

| 参数               | 类型      | 默认 / 范围   | 说明                                              |
| ---------------- | ------- | --------- | ----------------------------------------------- |
| `model_file`     | COMBO   | none      | 要加载的 3D 模型文件。选择 "none" 可跳过加载模型文件。也可以直接通过控件上传文件。 |
| `viewport_state` | LOAD_3D | —（连线输入）   | 当前视口状态，包含来自 3D 查看器的相机和模型信息。                     |
| `width`          | INT     | 1 \~ 4096 | 视口的渲染宽度，以像素为单位。                                 |
| `height`         | INT     | 1 \~ 4096 | 视口的渲染高度，以像素为单位。                                 |

## 输出

| 输出            | 类型                | 说明                |
| ------------- | ----------------- | ----------------- |
| model_3d      | FILE_3D           | FILE_3D           |
| model_3d_info | LOAD3D_MODEL_INFO | LOAD3D_MODEL_INFO |
| camera_info   | LOAD3D_CAMERA     | LOAD3D_CAMERA     |
| width         | INT               | 整数                |
| height        | INT               | 整数                |

## 怎么接

- **上游**：图像/潜空间/视频数据
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `model_file`（none）、`viewport_state`、`width`（1024） 开始填就能跑起来。典型接法：`图像` → 本节点 → `任何 INT 参数口`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![Load3DAdvanced 端口与连线示意](/svg/Load3DAdvanced.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[加载3D](/nodes/11/Load3D.md) · [预览3D](/nodes/11/Preview3D.md) · [保存GLB](/nodes/11/SaveGLB.md) · [保存 Splat](/nodes/11/SaveGaussianSplat.md) · [创建 3D 动画文件](/nodes/11/BuildPoseFile.md) · [Compose Camera Angle Prompt](/nodes/11/CameraAngle.md) · [创建相机信息](/nodes/11/CreateCameraInfo.md) · [获取 3D 组件](/nodes/11/Get3DComponents.md) · [创建 3D 文件（来自网格）](/nodes/11/MeshToFile3D.md) · [3D 预览（高级）](/nodes/11/Preview3DAdvanced.md) · [预览 Splat](/nodes/11/PreviewGaussianSplat.md) · [预览点云](/nodes/11/PreviewPointCloud.md)

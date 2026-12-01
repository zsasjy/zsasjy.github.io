---
title: "保存点云（SavePointCloud）"
description: "工作流终点：把结果写盘并回传前端预览。"
sidebar: false
---

<div class="node-meta"><code>SavePointCloud</code><span>3d</span><span>角色：输出落盘</span></div>

保存点云节点将3D点云文件保存到输出目录，并可选择为3D查看器提供预览数据。它处理文件命名和保存，同时传递相机和模型信息用于显示。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `model_3d` | FILE_3D_POINT_CLOUD_ANY,FILE_3D_PLY | —（连线输入） | 已保存的点云文件 |
| `filename_prefix` | STRING | 文本 | 保存文件名的前缀（默认："3d/ComfyUI"） |
| `viewport_state` | LOAD_3D | —（连线输入） | 包含相机和模型信息的当前视口状态 |
| `width` | INT | 1 ~ 4096 | 预览显示的宽度 |
| `height` | INT | 1 ~ 4096 | 预览显示的高度 |
| `model_3d_info`（选填） | LOAD3D_MODEL_INFO | —（连线输入） | 3D查看器的模型信息 |
| `camera_info`（选填） | LOAD3D_CAMERA | —（连线输入） | 3D查看器的相机信息 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| model_3d | FILE_3D_POINT_CLOUD_ANY | FILE_3D_POINT_CLOUD_ANY |
| model_3d_info | LOAD3D_MODEL_INFO | LOAD3D_MODEL_INFO |
| camera_info | LOAD3D_CAMERA | LOAD3D_CAMERA |
| width | INT | 整数 |
| height | INT | 整数 |

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：—（终点）
- **接线**：把 `model_3d` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

从 `model_3d`、`filename_prefix`（3d/ComfyUI）、`viewport_state` 开始填就能跑起来。典型上游是 `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![SavePointCloud 端口与连线示意](/svg/SavePointCloud.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[加载3D](/nodes/11/Load3D) · [预览3D](/nodes/11/Preview3D) · [保存GLB](/nodes/11/SaveGLB) · [保存 Splat](/nodes/11/SaveGaussianSplat) · [创建 3D 动画文件](/nodes/11/BuildPoseFile) · [Compose Camera Angle Prompt](/nodes/11/CameraAngle) · [创建相机信息](/nodes/11/CreateCameraInfo) · [获取 3D 组件](/nodes/11/Get3DComponents) · [加载3D（高级）](/nodes/11/Load3DAdvanced) · [创建 3D 文件（来自网格）](/nodes/11/MeshToFile3D) · [3D 预览（高级）](/nodes/11/Preview3DAdvanced) · [预览 Splat](/nodes/11/PreviewGaussianSplat)


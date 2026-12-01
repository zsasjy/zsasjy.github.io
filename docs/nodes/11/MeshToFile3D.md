---
title: "创建 3D 文件（来自网格）（MeshToFile3D）"
description: "按端口类型接入对应数据，完成自身的转换或计算。"
sidebar: false
---

<div class="node-meta"><code>MeshToFile3D</code><span>3d</span><span>角色：功能节点</span></div>

此节点将网格序列化为一个 GLB 文件对象，该对象可传递给 Save 3D 或 Preview 3D 节点。它会携带所有网格数据，包括 UV、颜色、法线、纹理、法线/环境光遮蔽/自发光贴图以及材质设置。对于包含多个项目的批次，仅使用第一个项目。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `mesh` | MESH · 网格 | —（连线输入） | MESH，含顶点/面片/材质。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| model_3d | FILE_3D_GLB | FILE_3D_GLB |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：同类型下游
- **接线**：上游由 Load3D / 3D 生成模型 提供 `mesh`，输出 `model_3d`（FILE_3D_GLB） 交给 同类型下游。

## 使用案例

从 `mesh` 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `同类型下游`。输出类型是 FILE_3D_GLB，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![MeshToFile3D 端口与连线示意](/svg/MeshToFile3D.svg)

## 同类节点

[加载3D](/nodes/11/Load3D) · [预览3D](/nodes/11/Preview3D) · [保存GLB](/nodes/11/SaveGLB) · [保存 Splat](/nodes/11/SaveGaussianSplat) · [创建 3D 动画文件](/nodes/11/BuildPoseFile) · [Compose Camera Angle Prompt](/nodes/11/CameraAngle) · [创建相机信息](/nodes/11/CreateCameraInfo) · [获取 3D 组件](/nodes/11/Get3DComponents) · [加载3D（高级）](/nodes/11/Load3DAdvanced) · [3D 预览（高级）](/nodes/11/Preview3DAdvanced) · [预览 Splat](/nodes/11/PreviewGaussianSplat) · [预览点云](/nodes/11/PreviewPointCloud)


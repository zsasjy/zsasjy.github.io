> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存GLB（SaveGLB）

<div class="node-meta"><code>SaveGLB</code><span>3d</span><span>角色：输出落盘</span><span class="star">★ 常用节点</span></div>

SaveGLB 节点将 3D 网格数据或 3D 文件输入保存到输出目录。它接受网格数据和常见 3D 文件格式（GLB、GLTF、OBJ、FBX、STL、USDZ、PLY、SPLAT、SPZ、KSPLAT），并使用指定的文件名前缀将其导出。网格输入会以 GLB 文件形式写入，每个批次项目一个文件；而 3D 文件输入则保留其原始格式进行保存。

## 参数

| 参数                | 类型                                                                                                                                                                                    | 默认 / 范围 | 说明                              |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------------------------- |
| `mesh`            | MESH,FILE_3D_GLB,FILE_3D_GLTF,FILE_3D_OBJ,FILE_3D_FBX,FILE_3D_STL,FILE_3D_USDZ,FILE_3D_PLY,FILE_3D_SPLAT,FILE_3D_SPZ,FILE_3D_KSPLAT,FILE_3D_SPLAT_ANY,FILE_3D_POINT_CLOUD_ANY,FILE_3D | —（连线输入） | MESH，含顶点/面片/材质。                 |
| `filename_prefix` | STRING                                                                                                                                                                                | 文本      | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。 |

## 输出

无输出端口，用于预览或落盘。

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：—（终点）
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

「保存GLB」是链路末端节点，本身不再向下游输出。从 `mesh`、`filename_prefix`（3d/ComfyUI） 开始填就能跑起来。典型上游是 `VAEDecode`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![SaveGLB 端口与连线示意](/svg/SaveGLB.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[加载3D](/nodes/11/Load3D.md) · [预览3D](/nodes/11/Preview3D.md) · [保存 Splat](/nodes/11/SaveGaussianSplat.md) · [创建 3D 动画文件](/nodes/11/BuildPoseFile.md) · [Compose Camera Angle Prompt](/nodes/11/CameraAngle.md) · [创建相机信息](/nodes/11/CreateCameraInfo.md) · [获取 3D 组件](/nodes/11/Get3DComponents.md) · [加载3D（高级）](/nodes/11/Load3DAdvanced.md) · [创建 3D 文件（来自网格）](/nodes/11/MeshToFile3D.md) · [3D 预览（高级）](/nodes/11/Preview3DAdvanced.md) · [预览 Splat](/nodes/11/PreviewGaussianSplat.md) · [预览点云](/nodes/11/PreviewPointCloud.md)

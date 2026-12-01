> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Compose Camera Angle Prompt（CameraAngle）

<div class="node-meta"><code>CameraAngle</code><span>3d</span><span>角色：文本工具</span></div>

此节点选择围绕主体的相机角度，并将该选择转换为两项内容：可供 3D 节点渲染的 `camera_info` 结构，以及可粘贴到提示词中的通俗英文镜头描述。主体位于场景原点，下游 3D 节点会在此处将模型居中，因此你在这里选择的角度与预览一致。 可在生成前用它来为渲染取景，或为图像或视频模型描述视角，例如 `front view eye-level shot medium shot`。节点中的 3D 预览会显示生成的相机位置。

## 参数

| 参数                 | 类型         | 默认 / 范围            | 说明                                                          |
| ------------------ | ---------- | ------------------ | ----------------------------------------------------------- |
| `horizontal_angle` | INT        | 0 \~ 360           | 围绕主体的方位角，单位为度：0 为正面，90 为右侧，180 为背面。（默认值：0）                  |
| `vertical_angle`   | INT        | -30 \~ 60          | 仰角，单位为度。负值表示从下往上看，正值表示从上往下看。（默认值：0）                         |
| `zoom`             | FLOAT      | 0.0 \~ 10.0，步长 0.1 | 对主体的镜头变焦：0 为广角镜头，10 为特写。该值也会传入 `camera_info.zoom`。（默认值：5.0） |
| `image`（选填）        | IMAGE · 图像 | —（连线输入）            | 可选参考图像，显示在 3D 预览中主体立方体的正面。                                  |
| `view`（选填）         | STRING     | 文本                 | —                                                           |

## 输出

| 输出          | 类型            | 说明            |
| ----------- | ------------- | ------------- |
| camera_info | LOAD3D_CAMERA | LOAD3D_CAMERA |
| prompt      | STRING        | 文本            |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：CLIPTextEncode.text / SaveText / 其他文本节点
- **接线**：纯文本处理：上游接 PrimitiveString 或上一级文本节点，输出接 CLIPTextEncode 的 `text`、SaveText 或文件名参数，用来批量生成/改写提示词。

## 使用案例

从 `horizontal_angle`（0）、`vertical_angle`（0）、`zoom`（5.0） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `CLIPTextEncode.text`。输出类型是 LOAD3D_CAMERA，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CameraAngle 端口与连线示意](/svg/CameraAngle.svg)

## 同类节点

[加载3D](/nodes/11/Load3D.md) · [预览3D](/nodes/11/Preview3D.md) · [保存GLB](/nodes/11/SaveGLB.md) · [保存 Splat](/nodes/11/SaveGaussianSplat.md) · [创建 3D 动画文件](/nodes/11/BuildPoseFile.md) · [创建相机信息](/nodes/11/CreateCameraInfo.md) · [获取 3D 组件](/nodes/11/Get3DComponents.md) · [加载3D（高级）](/nodes/11/Load3DAdvanced.md) · [创建 3D 文件（来自网格）](/nodes/11/MeshToFile3D.md) · [3D 预览（高级）](/nodes/11/Preview3DAdvanced.md) · [预览 Splat](/nodes/11/PreviewGaussianSplat.md) · [预览点云](/nodes/11/PreviewPointCloud.md)

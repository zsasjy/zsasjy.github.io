> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载 MediaPipe 人脸标记器（LoadMediaPipeFaceLandmarker）

<div class="node-meta"><code>LoadMediaPipeFaceLandmarker</code><span>model/loaders</span><span>角色：功能节点</span></div>

此节点加载一个 MediaPipe Face Landmarker v2 模型，用于检测图像中的人脸和面部特征点（例如眼睛、鼻子和嘴巴）。加载的模型将两个检测变体（短距离和全距离）与共享的网格数据、blendshapes 以及用于面部分析的规范几何体捆绑在一起。

## 参数

| 参数           | 类型    | 默认 / 范围      | 说明                              |
| ------------ | ----- | ------------ | ------------------------------- |
| `model_name` | COMBO | 文件/选项（运行时列出） | 来自 `models/detection/` 的人脸检测模型。 |

## 输出

| 输出                   | 类型                   | 说明                   |
| -------------------- | -------------------- | -------------------- |
| FACE_DETECTION_MODEL | FACE_DETECTION_MODEL | FACE_DETECTION_MODEL |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `FACE_DETECTION_MODEL` 供下游使用。

## 使用案例

从 `model_name`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 FACE_DETECTION_MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoadMediaPipeFaceLandmarker 端口与连线示意](/svg/LoadMediaPipeFaceLandmarker.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)

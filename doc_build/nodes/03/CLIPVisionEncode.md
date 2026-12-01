> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# CLIP视觉编码（CLIPVisionEncode）

<div class="node-meta"><code>CLIPVisionEncode</code><span>model/conditioning</span><span>角色：视觉编码</span><span class="star">★ 常用节点</span></div>

`CLIP Vision Encode` 节点是 ComfyUI 中的图像编码节点，用于通过 CLIP Vision 模型将输入图像转换为视觉特征向量。该节点是连接图像与文本理解的重要桥梁，广泛应用于各类 AI 图像生成与处理工作流中。 **节点功能** - **图像特征提取**：将输入图像转换为高维特征向量 - **多模态桥接**：为图像与文本的联合处理提供基础 - **条件生成**：为基于图像的条件生成提供视觉条件

## 参数

| 参数            | 类型                  | 默认 / 范围     | 说明                             |
| ------------- | ------------------- | ----------- | ------------------------------ |
| `clip_vision` | CLIP_VISION · 视觉编码器 | —（连线输入）     | 把参考图编码成视觉嵌入。                   |
| `image`       | IMAGE · 图像          | —（连线输入）     | RGB 图像输入；尺寸不一致会被缩放或裁切。         |
| `crop`        | COMBO               | center、none | disabled 拉伸变形；center 居中裁切保持比例。 |

## 输出

| 输出                 | 类型                 | 说明                 |
| ------------------ | ------------------ | ------------------ |
| CLIP_VISION_OUTPUT | CLIP_VISION_OUTPUT | CLIP_VISION_OUTPUT |

## 怎么接

- **上游**：CLIPVisionLoader
- **下游**：StyleModelApply / 参考条件节点
- **接线**：把 CLIPVisionLoader 的编码器与参考图接进来，输出的视觉嵌入接 StyleModelApply 或参考条件节点。

## 使用案例

从 `clip_vision`、`image`、`crop`（center、none） 开始填就能跑起来。典型接法：`CLIPVisionLoader` → 本节点 → `StyleModelApply`。输出类型是 CLIP_VISION_OUTPUT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CLIPVisionEncode 端口与连线示意](/svg/CLIPVisionEncode.svg)

## 同类节点

[ClipSetLastLayer](/nodes/03/CLIPSetLastLayer.md) · [ClipTextEncode](/nodes/03/CLIPTextEncode.md) · [内补模型条件](/nodes/03/InpaintModelConditioning.md) · [参考Latent](/nodes/03/ReferenceLatent.md) · [应用风格模型](/nodes/03/StyleModelApply.md) · [音频编码器编码](/nodes/03/AudioEncoderEncode.md) · [CLIP文本编码(ControlNet)](/nodes/03/CLIPTextEncodeControlnet.md) · [规格化视频Latent](/nodes/03/NormalizeVideoLatentStart.md) · [PiD 条件处理](/nodes/03/PiDConditioning.md) · [多参考潜空间](/nodes/03/ReferenceMultiLatent.md) · [ReferenceTimbreAudio](/nodes/03/ReferenceTimbreAudio.md) · [保存条件](/nodes/03/SaveConditioning.md)

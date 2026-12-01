> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Stable Cascade_超分辨率ControlNet（StableCascade_SuperResolutionControlnet）

<div class="node-meta"><code>StableCascade_SuperResolutionControlnet</code><span>experimental/stable cascade</span><span>角色：图像编码</span></div>

此节点属于实验性 Stable Cascade 组。它通过使用 VAE 对输入图像进行编码以创建 controlnet 输入，并为 Stable Cascade 流程的 stage C 和 stage B 生成空的（全零填充）潜空间占位符，从而为 Stable Cascade 超分辨率处理准备输入。

## 参数

| 参数      | 类型         | 默认 / 范围 | 说明                     |
| ------- | ---------- | ------- | ---------------------- |
| `image` | IMAGE · 图像 | —（连线输入） | RGB 图像输入；尺寸不一致会被缩放或裁切。 |
| `vae`   | VAE · 自编码器 | —（连线输入） | 用于编码输入图像的 VAE 模型       |

## 输出

| 输出               | 类型     | 说明  |
| ---------------- | ------ | --- |
| controlnet_input | IMAGE  | 图像  |
| stage_c          | LATENT | 潜空间 |
| stage_b          | LATENT | 潜空间 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供图像数据。从 `image`、`vae` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：图生图记得把降噪强度调低于 1，否则等于完全重绘。

## 端口与连线示意

![StableCascade_SuperResolutionControlnet 端口与连线示意](/svg/StableCascade_SuperResolutionControlnet.svg)

## 实战提示

- 图生图记得把降噪强度调低于 1，否则等于完全重绘。

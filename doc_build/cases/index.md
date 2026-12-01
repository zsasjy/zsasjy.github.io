> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 案例库

教程讲的是「最小可用」，这里放的是能直接抄去用的完整工作流：每个案例都给出节点链路、逐项参数、常见坑，以及一张按端口画出的连线图。

所有案例只用**官方内置节点**，不放第三方插件，所以你照着重连一定能跑通，不会卡在「缺少某个自定义节点」。

## 现有案例

| 案例                                 | 输入       | 输出 | 难度 | 核心节点                                      |
| ---------------------------------- | -------- | -- | -- | ----------------------------------------- |
| [文生图 · 含 LoRA](/cases/text2img.md) | 提示词      | 图片 | 入门 | KSampler、LoraLoader                       |
| [图生图 · 重绘](/cases/img2img.md)      | 图片 + 提示词 | 图片 | 入门 | VAEEncode、KSampler（denoise \< 1）          |
| [局部重绘 · 遮罩](/cases/inpaint.md)     | 图片 + 遮罩  | 图片 | 进阶 | VAEEncodeForInpaint、SetLatentNoiseMask    |
| [高清放大 · 二次采样](/cases/upscale.md)   | 图片       | 大图 | 进阶 | LatentUpscale、KSampler、UpscaleModelLoader |
| [文生视频](/cases/text2video.md)       | 提示词      | 视频 | 进阶 | WAN 采样链、SaveVideo                         |
| [图生视频](/cases/img2video.md)        | 图片       | 视频 | 进阶 | CLIPVisionEncode、图像条件采样                   |

## 三个通用规律

看完案例你会发现，不管多复杂的工作流，都是这三条在反复组合：

1. **一切从加载开始** —— 模型、图片、视频、音频各有专用加载节点，输出类型的颜色决定它能接到哪。
2. **中间是条件 + 潜空间** —— 文本、图片、遮罩最终都要变成 CONDITIONING 或 LATENT 才能进采样器。
3. **一切以解码 + 保存结束** —— 潜空间结果必须过 VAE 解码才变成图，视频还要再走一遍合成。

看懂这两端，中间插什么节点都只是「数据处理」。

## 怎么照着搭

不要一上来就追连线，按这个顺序做效率最高：

1. 先把**加载节点 + 保存节点**摆好，确认首尾通。
2. 中间填采样器，把 `model` `positive` `negative` `latent_image` 四个输入接上。
3. 跑一次，哪怕出的是噪点，先确认链路通。
4. 再加额外处理（LoRA、放大、遮罩），**每加一个跑一次**。

一次加五个节点再跑，报错了你不知道该查哪个，这是新手最常见的卡点。
